{
    "name": "HOPE Security Documents",
    "version": "17.0.1.0.0",
    "summary": "Security document control for HOPE DESIGN",
    "author": "HOPE DESIGN",
    "website": "https://example.com",
    "category": "Manufacturing",
    "license": "LGPL-3",
    "depends": ["mail", "stock", "sale_management", "approvals", "mrp", "quality"],
    "data": [
        "security/security_groups.xml",
        "security/ir.model.access.csv",
        "data/security_stage_data.xml",
        "views/security_job_views.xml",
        "views/security_menu.xml"
    ],
    "application": True,
    "installable": True,
}
