const {test}=require('node:test');
const assert=require('node:assert/strict');
const {validateManifest}=require('../scripts/validate-content.cjs');
const post=()=>({id:'example-001',approved:false,scheduled_at:'2030-01-01T20:00:00+06:00',timezone:'Asia/Dhaka',
  targets:['example-page'],message:'বাংলা এবং English source text.'});
const manifest=p=>({schema_version:1,posts:p});
test('valid unapproved multilingual content preserves editorial approval',()=>{
  const p=post(); assert.deepEqual(validateManifest(manifest([p])),{posts:1,approved:0});
  assert.equal(p.message,'বাংলা এবং English source text.');assert.equal(p.approved,false);
});
test('duplicates and ambiguous timezone labels fail validation',()=>{
  assert.throws(()=>validateManifest(manifest([post(),post()])),/Duplicate/);
  assert.throws(()=>validateManifest(manifest([{...post(),timezone:'BST'}])),/IANA/);
  assert.throws(()=>validateManifest(manifest([{...post(),scheduled_at:'2030-01-01T20:00:00'}])));
});
test('paths and URL credentials cannot escape the media policy',()=>{
  assert.throws(()=>validateManifest(manifest([{...post(),media:{kind:'image',mime:'image/png',path:'../private',sha256:'a'.repeat(64)}}])),/path/);
  assert.throws(()=>validateManifest(manifest([{...post(),link:'https://user:pass@example.com'}])),/URL/);
});
test('published runtime flags are rejected in the new editorial contract',()=>{
  assert.throws(()=>validateManifest(manifest([{...post(),published:true,facebook_post_id:'123_456'}])));
});
