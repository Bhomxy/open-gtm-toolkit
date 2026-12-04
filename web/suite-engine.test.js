const {mergeEvidence,makePrompt,outreach}=require("./suite-engine.js");
const cases=[["Case insensitive evidence match",()=>mergeEvidence([{company:"Alpha",industry:""}],[{company:" alpha ",industry:"SaaS",source:"https://example.org/about",observed_on:"2025-01-01",note:"Example"}])[0].industry==="SaaS"],
["Preserve original data",()=>mergeEvidence([{company:"A",industry:"Retail"}],[{company:"A",industry:"SaaS",source:"https://example.org",observed_on:"2025-01-01",note:"x"}])[0].industry==="Retail"],
["Missing evidence marked",()=>mergeEvidence([{company:"A"}],[])[0].evidence_status==="missing"],
["Invalid date prevents enrichment",()=>mergeEvidence([{company:"A",signal:""}],[{company:"A",signal:"hiring",source:"https://example.org",observed_on:"2025-02-30",note:"x"}])[0].signal===""],
["Duplicate evidence rejected",()=>{try{mergeEvidence([],[{company:"A"},{company:"a"}]);return false}catch{return true}}],
["Research prompt marks uncertainty",()=>makePrompt("research","A","offer","").includes("Do not invent facts")],
["ICP prompt permits no company",()=>makePrompt("icp","","offer","").includes("weights totalling 100")],
["Outreach prompt requires company",()=>{try{makePrompt("outreach","","offer","");return false}catch{return true}}],
["Offline outreach avoids invented facts",()=>!outreach("A","a demo","unverified funding").includes("unverified funding")],
["Offline draft requests verification",()=>outreach("A","a demo","notes").includes("Before sending")]];
for(const [name,fn] of cases){if(!fn())throw Error(name);console.log("PASS "+name)}
