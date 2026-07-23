type PrintJob={id:string;labels:{qr:string;kind:'REAM'|'CARTON'}[]};
class NiimbotPlugin{constructor(public model:string){} async print(label:PrintJob['labels'][number]){console.log(`printing ${label.kind} on ${this.model}`)}}
class SecureTrackPrintAgent{private printers=[new NiimbotPlugin('B21'),new NiimbotPlugin('B3S')]; async run(){console.log('Hope SecureTrack Local Print Agent online');} async process(job:PrintJob){for(const label of job.labels){await this.printers[0].print(label)}}}
new SecureTrackPrintAgent().run();
