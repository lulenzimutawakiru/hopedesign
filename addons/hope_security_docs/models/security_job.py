from odoo import api, fields, models, _
from odoo.exceptions import UserError


class SecurityApprovalStage(models.Model):
    _name = "security.approval.stage"
    _description = "Security Approval Stage"
    _order = "sequence, id"

    name = fields.Char(required=True)
    sequence = fields.Integer(default=10)
    code = fields.Selection(
        [
            ("request", "Production Request"),
            ("mgmt", "Management Approval"),
            ("security", "Security Officer Approval"),
            ("manufacturing", "Manufacturing Authorization"),
            ("quality", "Quality Validation"),
            ("packaging", "Packaging Approval"),
            ("dispatch", "Dispatch Approval"),
            ("customer", "Customer Confirmation"),
        ],
        required=True,
    )
    active = fields.Boolean(default=True)


class SecuritySerialRange(models.Model):
    _name = "security.serial.range"
    _description = "Security Serial Range"

    name = fields.Char(compute="_compute_name", store=True)
    security_job_id = fields.Many2one("security.job", required=True, ondelete="cascade")
    prefix = fields.Char(required=True, default="HD")
    start_number = fields.Integer(required=True)
    end_number = fields.Integer(required=True)
    next_number = fields.Integer(required=True)

    @api.depends("prefix", "start_number", "end_number")
    def _compute_name(self):
        for rec in self:
            rec.name = f"{rec.prefix}-{rec.start_number:06d}..{rec.end_number:06d}"

    @api.constrains("start_number", "end_number", "next_number")
    def _check_numbers(self):
        for rec in self:
            if rec.end_number < rec.start_number:
                raise UserError(_("End number cannot be below start number."))
            if rec.next_number < rec.start_number or rec.next_number > rec.end_number + 1:
                raise UserError(_("Next number must be in valid range."))


class SecurityAuditEvent(models.Model):
    _name = "security.audit.event"
    _description = "Security Audit Event"
    _order = "create_date desc"

    security_job_id = fields.Many2one("security.job", required=True, ondelete="cascade", index=True)
    event_type = fields.Selection(
        [
            ("create", "Created"),
            ("stage", "Stage Changed"),
            ("approve", "Approved"),
            ("reject", "Rejected"),
            ("dispatch", "Dispatch"),
            ("reprint", "Reprint"),
        ],
        required=True,
    )
    note = fields.Text()
    user_id = fields.Many2one("res.users", default=lambda self: self.env.user, required=True)


class SecurityJob(models.Model):
    _name = "security.job"
    _description = "Security Document Job"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(required=True, copy=False, readonly=True, default=lambda self: _("New"))
    partner_id = fields.Many2one("res.partner", required=True, tracking=True)
    product_id = fields.Many2one("product.product", required=True, tracking=True)
    sale_order_id = fields.Many2one("sale.order", tracking=True)
    quantity = fields.Float(required=True, default=1.0)
    stage_id = fields.Many2one("security.approval.stage", tracking=True, required=True)
    state = fields.Selection(
        [("draft", "Draft"), ("in_progress", "In Progress"), ("approved", "Approved"), ("done", "Done"), ("rejected", "Rejected")],
        default="draft",
        tracking=True,
    )
    serial_range_ids = fields.One2many("security.serial.range", "security_job_id")
    audit_event_ids = fields.One2many("security.audit.event", "security_job_id")
    requires_dispatch_authorization = fields.Boolean(default=True)
    notes = fields.Text()

    def _log_event(self, event_type, note=""):
        for rec in self:
            self.env["security.audit.event"].create({
                "security_job_id": rec.id,
                "event_type": event_type,
                "note": note,
            })

    @api.model_create_multi
    def create(self, vals_list):
        seq = self.env["ir.sequence"].next_by_code("security.job")
        for vals in vals_list:
            if vals.get("name", _("New")) == _("New"):
                vals["name"] = seq or _("New")
            if not vals.get("stage_id"):
                first_stage = self.env["security.approval.stage"].search([], order="sequence asc", limit=1)
                vals["stage_id"] = first_stage.id
        records = super().create(vals_list)
        records._log_event("create", "Security job created")
        return records

    def write(self, vals):
        tracked_stage = "stage_id" in vals
        res = super().write(vals)
        if tracked_stage:
            for rec in self:
                rec._log_event("stage", f"Moved to stage: {rec.stage_id.name}")
        return res

    def action_start(self):
        self.write({"state": "in_progress"})

    def action_approve(self):
        for rec in self:
            next_stage = self.env["security.approval.stage"].search([
                ("sequence", ">", rec.stage_id.sequence)
            ], order="sequence asc", limit=1)
            if next_stage:
                rec.stage_id = next_stage.id
                rec.state = "in_progress"
                rec._log_event("approve", f"Approved and moved to {next_stage.name}")
            else:
                rec.state = "approved"
                rec._log_event("approve", "Final approval completed")

    def action_reject(self):
        self.write({"state": "rejected"})
        self._log_event("reject", "Security job rejected")

    def action_dispatch(self):
        for rec in self:
            if rec.state not in ("approved", "done"):
                raise UserError(_("Only approved security jobs can be dispatched."))
            rec.state = "done"
            rec._log_event("dispatch", "Job dispatched")
