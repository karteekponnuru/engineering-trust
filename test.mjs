import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
import vm from 'node:vm';
const src=readFileSync('docs/accuracy.html','utf8').split('<script>')[1].split('</script>')[0];
new vm.Script(src);
const model=vm.runInNewContext(src.split('const $=')[0]+';model');
assert.deepEqual({...model(100,95,5,5)},{tp:95,fp:495,alerts:590,tn:9405,miss:5,minutes:2950});
assert.equal(model(100,95,1,5).minutes,970);
assert.equal(model(100,0,0,5).alerts,0);
for(let n=10;n<=1000;n+=10)for(let r=0;r<=100;r+=5)for(let f=0;f<=100;f++){
 const {tp,fp,alerts,miss,tn}=model(n,r,f/10,5);
 assert.equal(tp+fp+miss+tn,10000);
 assert.equal(tp+miss,n);
 assert.equal(alerts,tp+fp);
}
console.log('212,100 combinations and three reference cases passed');
