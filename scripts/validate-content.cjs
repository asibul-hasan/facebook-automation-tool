const fs=require('node:fs');
const path=require('node:path');
const crypto=require('node:crypto');
const Ajv=require('ajv');
const addFormats=require('ajv-formats');
const ajv=new Ajv({strict:false,allErrors:true}); addFormats(ajv);
const schema=ajv.compile(require('../schemas/content-v1.schema.json'));
function validPath(p) {
  return !p.startsWith('/') && !p.includes('\\') && !p.includes('\0') &&
    p.split('/').every(s=>s && !['.','..','.git'].includes(s));
}
function validateManifest(manifest) {
  if(!schema(manifest))throw new Error('Manifest failed structural schema validation');
  const ids=new Set();
  for(const post of manifest.posts){
    if(ids.has(post.id))throw new Error('Duplicate content ID'); ids.add(post.id);
    if(new Set(post.targets).size!==post.targets.length)throw new Error('Duplicate target');
    if(post.timezone!=='UTC' && !post.timezone.includes('/'))throw new Error('Use an IANA timezone');
    try{new Intl.DateTimeFormat('en',{timeZone:post.timezone});}catch{throw new Error('Invalid timezone');}
    if(post.expires_at && Date.parse(post.expires_at)<=Date.parse(post.scheduled_at))throw new Error('Invalid expiry');
    for(const url of [post.link,post.media?.url].filter(Boolean)){
      const u=new URL(url);
      if(u.protocol!=='https:' || u.username || u.password || u.search || u.hash || (u.port && u.port!=='443'))
        throw new Error('Invalid public URL policy');
    }
    if(post.media){
      if(Boolean(post.media.path)===Boolean(post.media.url))throw new Error('Choose one media locator');
      if(post.media.path && !validPath(post.media.path))throw new Error('Invalid relative media path');
      if((post.media.kind==='video')!==(post.media.mime==='video/mp4'))throw new Error('Media kind/MIME mismatch');
      if(post.link)throw new Error('Put media-post links in message text');
    }
  }
  return {posts:manifest.posts.length,approved:manifest.posts.filter(p=>p.approved).length};
}
function validateFile(file,root=path.resolve(__dirname,'..')) {
  const stat=fs.statSync(file);
  if(!stat.isFile() || stat.size>1048576)throw new Error('Manifest exceeds size policy');
  const manifest=JSON.parse(fs.readFileSync(file,'utf8'));
  const result=validateManifest(manifest);
  for(const post of manifest.posts){
    if(!post.media?.path)continue;
    const asset=path.resolve(root,post.media.path);
    const relative=path.relative(fs.realpathSync(root),fs.realpathSync(asset));
    if(relative.startsWith('..') || path.isAbsolute(relative) || fs.lstatSync(asset).isSymbolicLink())throw new Error('Asset leaves repository');
    const info=fs.statSync(asset);
    if(!info.isFile() || info.size<=0 || info.size>104857600)throw new Error('Invalid asset size');
    const hash=crypto.createHash('sha256').update(fs.readFileSync(asset)).digest('hex');
    if(hash!==post.media.sha256)throw new Error('Asset hash mismatch');
  }
  return result;
}
module.exports={validateManifest,validateFile};
if(require.main===module){
  try{console.log(JSON.stringify({valid:true,...validateFile(process.argv[2]??path.resolve(__dirname,'../content-v1.json'))}));}
  catch{console.error('Content validation failed; review the manifest, timezone, IDs, URLs and media hashes.');process.exitCode=1;}
}
