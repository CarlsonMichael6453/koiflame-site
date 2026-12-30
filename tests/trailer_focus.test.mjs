import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
const script=fs.readFileSync('script.js','utf8');
const start=script.indexOf('  (function () {\n    var launches');
const end=script.indexOf('\n  /* ============================================================',start);
assert(start>=0 && end>start);
const code=script.slice(start,end);
class Fake {
  constructor(){this.events={};this.focused=0}
  addEventListener(k,fn){(this.events[k]??=[]).push(fn)}
  emit(k,event={}){for(const cb of this.events[k]??[])cb(event)}
  focus(){this.focused++}
}
class Dialog extends Fake {
  constructor(slug){super();this.open=false;this.video={attrs:{'data-trailer-src':`games/${slug}/trailer.mp4`},played:0,paused:0,currentTime:4,getAttribute(k){return this.attrs[k]||null},setAttribute(k,v){this.attrs[k]=v},play(){assert(this.attrs.src);this.played++;return Promise.resolve()},pause(){this.paused++}};this.closeBtn=new Fake()}
  querySelector(s){return s==='video'?this.video:this.closeBtn}
  showModal(){this.open=true}
  close(){this.open=false;this.emit('close')}
}
const a=new Fake,b=new Fake,c=new Fake,d=new Fake,dialog=new Dialog('azhurel'),apron=new Dialog('apron-pocket'),lull=new Dialog('lullavelle');
c.getAttribute=()=> 'trailer-apron-pocket'; d.getAttribute=()=> 'trailer-lullavelle';
for(const x of [a,b])x.getAttribute=()=> 'trailer-azhurel';
vm.runInNewContext(code,{HTMLDialogElement:Dialog,document:{querySelectorAll:()=>[a,b,c,d],getElementById:(id)=>({'trailer-azhurel':dialog,'trailer-apron-pocket':apron,'trailer-lullavelle':lull}[id])}});
for(const x of [dialog,apron,lull]){assert.equal(x.events.close.length,1);assert.equal(x.video.getAttribute('src'),null);assert.equal(x.video.played,0);}
assert.equal(dialog.closeBtn.events.click.length,1);
const click=()=>({button:0,preventDefault(){}});
a.emit('click',click());assert(dialog.open);assert.equal(dialog.video.played,1);
dialog.closeBtn.emit('click');assert(!dialog.open);assert.equal(a.focused,1);assert.equal(b.focused,0);assert.equal(dialog.video.currentTime,0);
b.emit('click',click());assert.equal(dialog.video.played,2);dialog.emit('click',{target:dialog});
assert(!dialog.open);assert.equal(a.focused,1);assert.equal(b.focused,1);
a.emit('click',{...click(),ctrlKey:true});assert.equal(dialog.video.played,2);
c.emit('click',click());assert.equal(apron.video.getAttribute('src'),'games/apron-pocket/trailer.mp4');assert.equal(lull.video.getAttribute('src'),null);apron.closeBtn.emit('click');assert.equal(apron.video.paused,1);assert.equal(c.focused,1);
d.emit('click',click());assert.equal(lull.video.getAttribute('src'),'games/lullavelle/trailer.mp4');assert.equal(lull.video.played,1);lull.close();assert.equal(lull.video.paused,1);assert.equal(d.focused,1);
console.log('Three independent players, lazy source, trailer focus: shared dialog, each opener, close, reset, backdrop and modified click all pass.');
