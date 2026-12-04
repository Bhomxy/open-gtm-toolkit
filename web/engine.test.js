const {parseCSV,rankCompanies,exportCSV,sample,defaultConfig:config}=require("./engine.js");
const cases = [["Default ranking",()=>JSON.stringify(rankCompanies(parseCSV(sample),config).map(x=>x.score))==="[100,70,60,50,0]"],
["Quoted commas and escaped quotes",()=>parseCSV('company,industry,employees,region,signal\n"A, ""Inc""",saas,10,Ghana,none')[0].company==='A, "Inc"'],
["Multiline fields",()=>parseCSV('company,industry,employees,region,signal\n"A\nB",saas,10,Ghana,none')[0].company==="A\nB"],
["Invalid headers rejected",()=>{try{parseCSV('company\nA');return false}catch{return true}}],
["Invalid row rejected",()=>{try{parseCSV(sample+'\nA,saas');return false}catch{return true}}],
["Invalid weights rejected",()=>{try{rankCompanies(parseCSV(sample),{...config,weights:[30,30,20,10]});return false}catch{return true}}],
["Custom weights applied",()=>rankCompanies(parseCSV(sample),{...config,weights:[0,100,0,0]})[0].score===100],
["Missing employees do not earn size points",()=>rankCompanies(parseCSV(sample),config).find(r=>r.company==='Example Epsilon').score===0],
["Formula injection protected",()=>exportCSV([{company:'=1+1'}]).includes("\"'=1+1\"")],
["Invalid employee range rejected",()=>{try{rankCompanies(parseCSV(sample),{...config,min:200,max:10});return false}catch{return true}}]];
for(const [name,fn] of cases){if(!fn())throw Error(name);console.log("PASS "+name)}
console.log(cases.length+" tests passed");
