import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const note=readFileSync('docs/accuracy.html','utf8');
const real=100*.95, falseAlarms=9900*.05;
for(const [count,time] of [[real,'7h 55m'],[falseAlarms,'41h 15m'],[real+falseAlarms,'49h 10m']]){
 assert.equal(Math.floor(count*5/60)+'h '+count*5%60+'m',time);
 assert.ok(note.includes(time));
}
assert.ok(readFileSync('docs/index.html','utf8').includes('href="accuracy.html"'));
