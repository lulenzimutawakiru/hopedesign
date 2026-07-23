Deno.serve(async () => Response.json({jobs:[], agentProtocol:'websocket-or-rest', retryPolicy:'exponential-backoff'}));
