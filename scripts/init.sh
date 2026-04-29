#!/usr/bin/env bash
set -euo pipefail

docker compose up -d

echo "Odoo is starting on http://localhost:8069"
echo "Create a database from the web UI, then install module: hope_security_docs"
