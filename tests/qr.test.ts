import { describe, expect, it } from 'vitest';
import { createSecurePayload, verifyPayload } from '../lib/qr';
describe('secure QR payloads',()=>{it('creates verifiable non-sequential payloads',()=>{const p=createSecurePayload('REAM'); expect(p.uuid).toContain('-7'); expect(verifyPayload(p)).toBe(true);});});
