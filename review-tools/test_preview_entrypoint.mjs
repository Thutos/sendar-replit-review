/** Sendar: external-process test of the frozen Replit Run entrypoint, not host acceptance. */
import {test} from 'node:test';
import assert from 'node:assert/strict';
import {spawn} from 'node:child_process';
import {get} from 'node:http';
import {once} from 'node:events';
import {fileURLToPath} from 'node:url';
const root=fileURLToPath(new URL('../',import.meta.url));
function read(path) {
  return new Promise((resolve,reject)=>{
    const req=get({host:'127.0.0.1',port:3000,path},res=>{
      let body='';res.setEncoding('utf8');res.on('data',chunk=>body+=chunk);
      res.on('end',()=>resolve({status:res.statusCode,body}));
    });req.on('error',reject);req.setTimeout(3000,()=>req.destroy(new Error('HTTP timeout')));
  });
}
test('frozen Run entrypoint starts, serves mock report, and terminates', {timeout:45000}, async()=>{
  const child=spawn(process.execPath,['preview.mjs'],{
    cwd:root,env:{SENDAR_API_KEY:'POISON_ENTRYPOINT_SECRET',SENDAR_ALLOW_LIVE:'true'},
    stdio:['ignore','pipe','pipe'],
  });
  let stdout='',stderr='';
  const exited=once(child,'exit');
  try {
    await new Promise((resolve,reject)=>{
      const timer=setTimeout(()=>reject(new Error('Preview readiness timeout')),35000);
      child.stdout.on('data',chunk=>{stdout+=chunk;if(stdout.includes('Preview ready')){clearTimeout(timer);resolve();}});
      child.stderr.on('data',chunk=>{stderr+=chunk;});
      child.once('error',error=>{clearTimeout(timer);reject(error);});
      child.once('exit',code=>{clearTimeout(timer);reject(new Error(`Preview exited before ready: ${code}; ${stderr}`));});
    });
    const page=await read('/');assert.equal(page.status,200);
    assert.match(page.body,/does not prove Replit execution/);
    const download=await read('/review-result.json');assert.equal(download.status,200);
    const report=JSON.parse(download.body);assert.equal(report.version,'0.1.7');assert.equal(report.result,'pass');
    assert.ok(!download.body.includes('POISON_ENTRYPOINT_SECRET'));
    assert.equal((await read('/.env')).status,404);
  } finally {
    child.kill('SIGTERM');
    await exited;
  }
});
