const path=require('path'),{pathToFileURL}=require('url')
process.chdir(__dirname)
let pw
try{pw=require('playwright')}catch{pw=require(path.join(require('os').homedir(),'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright'))}
;(async()=>{
const browser=await pw.chromium.launch({channel:'chrome'})
try{for(let name of ['flyer','fold','book']){
const page=await browser.newPage()
await page.goto(pathToFileURL(path.resolve(name+'.html')).href)
await page.emulateMedia({media:'print'})
await page.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode()))})
console.log(name,await page.evaluate(()=>[...document.querySelectorAll('article')].map(a=>[a.scrollHeight-a.clientHeight,...[...a.querySelectorAll('h1,h2,h3,label,p')].filter(e=>e.offsetHeight>2.1*parseFloat(getComputedStyle(e).lineHeight)).map(e=>e.innerText)])))
await page.pdf({path:name+'.tmp.pdf',preferCSSPageSize:true,printBackground:true})
await page.close()
}}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
