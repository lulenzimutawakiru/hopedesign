insert into companies(name) values('Hope Design Group Ltd');
insert into permissions(key,description) values('qr.generate','Generate secure QR codes'),('print.batch','Print batch labels'),('print.reprint','Authorize protected reprints'),('carton.create','Create five-ream cartons'),('inventory.move','Move custody locations'),('audit.read','Read immutable audit logs') on conflict do nothing;
