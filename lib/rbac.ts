import type { Permission, Role } from './types';
export const rolePermissions: Record<Role, Permission[]> = {
  super_admin:['production.create','production.approve','qr.generate','print.batch','print.reprint','carton.create','inventory.move','reports.export','admin.users','audit.read'],
  managing_director:['production.approve','reports.export','audit.read'], operations_manager:['production.create','production.approve','qr.generate','print.batch','carton.create','inventory.move','reports.export','audit.read'],
  production_manager:['production.create','production.approve','qr.generate','print.batch','print.reprint','carton.create','reports.export'], production_supervisor:['production.create','qr.generate','print.batch','carton.create'], production_operator:['carton.create'], quality_assurance:['production.approve','audit.read'], warehouse_manager:['inventory.move','reports.export'], warehouse_clerk:['inventory.move'], sales_manager:['reports.export'], sales_executive:[], distributor:[], retailer:[], customer_service:['audit.read'], auditor:['audit.read','reports.export'], read_only:[]
};
export function can(role: Role, permission: Permission){ return rolePermissions[role].includes(permission); }
