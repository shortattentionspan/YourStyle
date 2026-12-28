const R='/home/user/yourstyle/';const cfg=require(R+'src/pkjs/config.json'),pk=require(R+'package.json').pebble.messageKeys;
let keys={};(function v(n){if(Array.isArray(n))return n.forEach(v);if(n.items)v(n.items);if(n.messageKey&&n.messageKey!='presetblob')keys[n.messageKey]=n})(cfg);
console.log('config keys',Object.keys(keys).length,'pkg',pk.length,'undeclared',Object.keys(keys).filter(k=>!pk.includes(k)),'dups',pk.length-new Set(pk).size);
let sz=1;for(const k in keys)sz+=7+(typeof keys[k].defaultValue=='string'&&keys[k].type!='color'?String(keys[k].defaultValue).length+1:4);console.log('dict bytes',sz,'smallest inbox 1472');
function load(file){const w={};global.window=w;const mk=k=>({messageKey:k,config:keys[k]||{},get(){return ''},set(){},on(){},hide(){},show(){},$manipulatorTarget:[{}],trigger(){}});
 const items=Object.keys(keys).map(mk);const c={EVENTS:{AFTER_BUILD:1},on(e,f){this.f=f},getAllItems:()=>items,getItemById:()=>mk('x'),getItemByMessageKey:()=>mk('x'),getItemsByGroup:()=>[]};
 require(file).call(c);c.f();return w._presetCodec}
const n=load(R+'src/pkjs/custom-clay.js'),o=load('/tmp/claude-0/s/257296309176/scratchpad/old-clay.js');
const d={...n.defaults};
console.log('reverse roundtrip',n.decode(n.encode({...d,reversedial:true})).reversedial, 'normal',n.decode(n.encode(d)).reversedial);
const oc=o.encode({...o.defaults,hourlength:40});const r=n.decode(oc);console.log('old code in new',r.hourlength,r.reversedial);
