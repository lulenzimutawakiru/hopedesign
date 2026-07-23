import { createHash, randomUUID } from 'crypto';
export type SecureQrPayload={version:1;type:'REAM'|'CARTON';uuid:string;token:string;signature:string;checksum:string};
export function uuidV7Like(){ const now=Date.now().toString(16).padStart(12,'0'); return `${now.slice(0,8)}-${now.slice(8,12)}-7${randomUUID().slice(15)}`; }
export function checksum(input:string){ return createHash('sha256').update(input).digest('hex').slice(0,16); }
export function createSecurePayload(type:'REAM'|'CARTON', secret='dev-secret'): SecureQrPayload { const uuid=uuidV7Like(); const token=Buffer.from(`${type}:${uuid}:${Date.now()}`).toString('base64url'); const signature=createHash('sha512').update(`${token}.${secret}`).digest('base64url'); return {version:1,type,uuid,token,signature,checksum:checksum(`${uuid}.${token}.${signature}`)}; }
export function verifyPayload(payload: SecureQrPayload){ return payload.checksum===checksum(`${payload.uuid}.${payload.token}.${payload.signature}`); }
