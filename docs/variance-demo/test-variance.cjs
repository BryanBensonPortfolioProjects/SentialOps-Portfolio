const fs=require('node:fs'), path=require('node:path'),vm=require('node:vm'), assert=require('node:assert/strict');
const html=fs.readFileSync(path.join(__dirname,'variance-demo.html'),'utf8');
const code=html.match(/<script id="calculation">([\s\S]*?)<\/script>/)[1];
const ctx={module:{exports:{}}};vm.runInNewContext(code,ctx);const {analyze,summarize,SAMPLE}=ctx.module.exports;
const checks=[
 ['both thresholds exceeded',{budget:4000,actual:4700,eligible:true},'Evidence required'],
 ['dollar threshold exactly met',{budget:3000,actual:3500,eligible:true},'No note required'],
 ['percent threshold exactly met',{budget:20000,actual:21000,eligible:true},'No note required'],
 ['negative variance uses magnitude',{budget:2500,actual:1800,eligible:true},'Evidence required'],
 ['excluded row never flags',{budget:1000,actual:2000,eligible:false},'Excluded'],
 ['zero budget remains unknown percent',{budget:0,actual:300,eligible:true},'Check zero budget'],
 ['missing amount is not zero',{budget:1000,actual:null,eligible:true},'Check missing/invalid amount'],
 ['negative input rejected',{budget:-1,actual:0,eligible:true},'Check missing/invalid amount'],
 ['below percentage threshold despite dollar exceedance',{budget:20000,actual:20700,eligible:true},'No note required'],
 ['below dollar threshold despite percentage exceedance',{budget:100,actual:200,eligible:true},'No note required']
];
for(const [name,row,expected] of checks){assert.equal(analyze(row,500,5).status,expected,name);console.log('PASS',name);}
assert.equal(analyze({budget:0,actual:300,eligible:true},500,5).pct,null);console.log('PASS zero-budget percentage remains null');
assert.equal(analyze(SAMPLE[0],-1,5).status,'Invalid threshold');console.log('PASS invalid threshold');
const totals=summarize(SAMPLE,500,5);assert.equal(totals.budget,29500);assert.equal(totals.actual,31300);assert.equal(totals.variance,1800);assert.equal(totals.flags,2);assert.equal(totals.invalid,1);console.log('PASS summary totals and flags (excluded subtotal not double-counted)');
