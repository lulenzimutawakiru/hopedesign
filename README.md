# HOPE DESIGN ERP (Working Odoo 17 Application)

This repository now contains a runnable Odoo 17 stack and a custom enterprise module for HOPE DESIGN security-document production control.

## What is implemented

- Dockerized **Odoo 17 + PostgreSQL 15** deployment.
- Custom Odoo addon: `hope_security_docs`.
- Security document workflow with 8 approval stages.
- Serial range management and audit events.
- Role groups for Security Officer and Security Manager.
- Menus, list/form views, actions, and access controls.

## Repository Structure

- `docker-compose.yml` — app and database services
- `config/odoo.conf` — Odoo runtime configuration
- `addons/hope_security_docs/` — custom module
- `scripts/init.sh` — startup helper script
- `HOPE_DESIGN_ODOO17_ENTERPRISE_IMPLEMENTATION.md` — full enterprise blueprint

## Quick Start

1. Start the platform:
   ```bash
   ./scripts/init.sh
   ```
2. Open Odoo: `http://localhost:8069`
3. Create a new database.
4. Activate developer mode.
5. Apps → Update Apps List.
6. Install module **HOPE Security Documents** (`hope_security_docs`).

## Demo Flow

1. Go to **Security Documents → Security Jobs**.
2. Create a Security Job with customer, product, quantity.
3. Add serial ranges.
4. Progress with **Start** then **Approve Stage** through each required stage.
5. Review immutable audit entries in the Audit Log tab.
6. Mark final dispatch with **Dispatch**.

## Credentials (default container env)

- PostgreSQL user: `odoo`
- PostgreSQL password: `odoo`
- Odoo master password: `admin`

> For production, replace all defaults, enforce TLS + MFA, and add backup/monitoring.
