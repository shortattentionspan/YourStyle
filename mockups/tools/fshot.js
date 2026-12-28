const {chromium}=require('playwright');const S='/tmp/claude-0/s/257296309176/scratchpad/';(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2,viewport:{width:360,height:1560}});
await p.goto('file://'+S+'page.html');await p.waitForTimeout(1000);await p.click('text=Number Fonts');await p.waitForTimeout(300);
await p.evaluate(()=>document.getElementById('heading-numberfonts')?.scrollIntoView()||[...document.querySelectorAll('.section')].find(s=>/number fonts/i.test(s.innerText)).scrollIntoView());
await p.click('img >> nth=3');console.log('tap on 4th picture selects',await p.evaluate(()=>window._clayConfig.getItemByMessageKey('numbertype').get()));
await p.screenshot({path:S+'font-preview.png'});await b.close()})()
