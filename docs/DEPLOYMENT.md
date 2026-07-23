# Hope SecureTrack Deployment

Deploy the Next.js application to Vercel and apply Supabase migrations from `supabase/migrations`. Configure Supabase Auth, Storage, Realtime, Edge Functions, Sentry DSN, Vercel Analytics, JWT secrets, QR signing keys, AES encryption keys, and environment-specific projects for development, staging, and production.

## Required environment variables
- `NEXT_PUBLIC_SUPABASE_URL`
- `NEXT_PUBLIC_SUPABASE_ANON_KEY`
- `SUPABASE_SERVICE_ROLE_KEY`
- `QR_SIGNATURE_PRIVATE_KEY`
- `QR_SIGNATURE_PUBLIC_KEY`
- `PAYLOAD_ENCRYPTION_KEY`
- `SENTRY_DSN`
