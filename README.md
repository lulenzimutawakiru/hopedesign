# Hope SecureTrack

Enterprise QR authentication, manufacturing traceability, cartonization, inventory, verification, and batch printing platform for **Hope Design Group Ltd**.

## Platform

- **Frontend:** Next.js 15+, React 19, TypeScript, Tailwind CSS, TanStack Query-ready architecture.
- **Backend:** Supabase PostgreSQL, Auth, RLS, Edge Functions, Storage, Realtime.
- **Deployment:** Vercel, Supabase migrations, GitHub Actions CI/CD.
- **Printing:** Local Windows-oriented print agent architecture for Niimbot B21, B3S, B18, and future plugin models.
- **Security:** Tenant-aware schema, RLS policies, immutable audit logs, signed/encrypted QR payload design, least-privilege RBAC.

## Key modules

- Enterprise dashboard with production, printing, inventory, and counterfeit intelligence cards.
- Production batch management with status lifecycle from Draft to Archived.
- Secure QR payload generation without exposing database IDs or sequential references.
- Cartonization workflow enforcing five compatible reams per carton.
- Public product verification portal.
- Normalized Supabase schema for companies, factories, warehouses, products, batches, QR codes, reams, cartons, printers, print jobs, verification logs, fraud alerts, and audit logs.
- Supabase Edge Functions for QR verification, QR generation, and print job exchange.
- Documentation for deployment, users, administrators, backup/recovery, and OpenAPI.

## Development

```bash
npm install
npm run dev
```

## Validation

```bash
npm run typecheck
npm test
npm run build
```

> The legacy Odoo proof-of-concept remains under `addons/` for reference, but Hope SecureTrack is implemented as a Supabase + Vercel cloud application.
