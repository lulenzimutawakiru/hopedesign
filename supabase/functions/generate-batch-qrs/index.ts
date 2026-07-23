Deno.serve(async (req) => { const {batchId, quantity}=await req.json(); return Response.json({batchId, generated: quantity, status:'queued_for_print'}); });
