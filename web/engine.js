function parseCSV(text) {
  text=text.replace(/^\uFEFF/,'');const rows=[];let row=[],field='',quoted=false,closed=false;
  const push=()=>{row.push(field);field='';closed=false};
  const end=()=>{push();if(row.some(v=>v!==''))rows.push(row);row=[]};
  for(let i=0;i<text.length;i++){const c=text[i];if(quoted){if(c==='"'){if(text[i+1]==='"'){field+='"';i++}else{quoted=false;closed=true}}else field+=c;continue}
  if(c===','){push();continue}if(c==='\r'||c==='\n'){if(c==='\r'&&text[i+1]==='\n')i++;end();continue}
  if(closed)throw Error('Unexpected character after closing quote.');
  if(c==='"'){if(field)throw Error('Unexpected quote in CSV field.');quoted=true}else field+=c}
  if(quoted)throw Error('Unclosed CSV quote.');if(field||row.length||closed)end();
  if(!rows.length)throw Error('CSV is empty.');
  const header=rows.shift().map(v=>v.trim().toLowerCase());
  const required=['company','industry','employees','region','signal'];
  if(new Set(header).size!==header.length||required.some(k=>!header.includes(k)))throw Error('CSV requires unique headers: '+required.join(', '));
  if(rows.length>10000)throw Error('Maximum 10,000 companies.');
  return rows.map((r,i)=>{if(r.length!==header.length)throw Error('Wrong column count on data row '+(i+1));const obj=Object.fromEntries(required.map(k=>[k,r[header.indexOf(k)]]));if(!obj.company.trim())throw Error('Missing company on data row '+(i+1));return obj})
}

function rankCompanies(rows, config){
  const norm=s=>String(s).trim().toLowerCase();
  const groups=['industries','regions','signals'].map(k=>new Set(config[k].split(',').map(norm).filter(Boolean)));
  const w=config.weights;if(w.length!==4||w.some(v=>!Number.isInteger(v)||v<0)||w.reduce((a,b)=>a+b,0)!==100)throw Error('Four non-negative integer weights must total 100.');
  if(!Number.isInteger(config.min)||!Number.isInteger(config.max)||config.min<1||config.max<config.min)throw Error('Enter a valid employee range (minimum 1).');
  return rows.map(r=>{const n=/^\d+$/.test(r.employees.trim())?Number(r.employees):NaN;const flags=[groups[0].has(norm(r.industry)),n>=config.min&&n<=config.max,groups[1].has(norm(r.region)),groups[2].has(norm(r.signal))];
  const score=flags.reduce((sum,yes,i)=>sum+(yes?w[i]:0),0);return {...r,score,priority:score>=80?'High':score>=50?'Medium':'Low',reasons:flags.map((yes,i)=>yes&&w[i]?['Industry','Size','Region','Signal'][i]+' +'+w[i]:null).filter(Boolean).join('; ')||'No matching criteria'}}).sort((a,b)=>b.score-a.score)
}

function exportCSV(rows){
 const keys=['company','industry','employees','region','signal','score','priority','reasons'];
 const cell=v=>{let s=String(v??'');if(/^[\s]*[=+\-@]|^[\t\r\n]/.test(s))s="'"+s;return '"'+s.replace(/"/g,'""')+'"'};
 return [keys.join(','),...rows.map(r=>keys.map(k=>cell(r[k])).join(','))].join('\r\n')
}

const sample = "company,industry,employees,region,signal\nExample Alpha,saas,45,Nigeria,hiring\nExample Beta,retail,100,Ghana,none\nExample Gamma,software,500,United Kingdom,expansion\nExample Delta,it services,20,Canada,none\nExample Epsilon,manufacturing,,Canada,none";
const defaultConfig = {"industries":"saas, software, it services","regions":"Nigeria, Ghana, United Kingdom","signals":"hiring, funding, expansion","min":10,"max":200,"weights":[30,30,20,20]};
if (typeof module !== "undefined") module.exports = {parseCSV,rankCompanies,exportCSV,sample,defaultConfig};
