const fs = require('node:fs');
const path = require('node:path');
const http = require('node:http');
const crypto = require('node:crypto');
const root = path.join(__dirname, 'game');
const manifest = JSON.parse(fs.readFileSync(path.join(__dirname,'files.json'),'utf8'));
function digest(data) {return crypto.createHash('sha256').update(data).digest('hex');}
for (const [name, hash] of Object.entries(manifest)) {
  if (digest(fs.readFileSync(path.join(__dirname,name))) !== hash) throw Error('Mismatch: '+name);
}
if (fs.readdirSync(path.join(root,'extension')).join() !== '无名AI') throw Error('Extension directory mismatch');
console.log('Verified',Object.keys(manifest).length,'files');
if(process.argv.includes('--verify')) process.exit(0);
const manual = JSON.parse(fs.readFileSync(path.join(__dirname,'manual.json')));
const types={'.js':'text/javascript','.mjs':'text/javascript','.ts':'text/javascript','.json':'application/json','.html':'text/html','.css':'text/css','.woff2':'font/woff2','.png':'image/png','.jpg':'image/jpeg'};
const server=http.createServer((req,res)=>{
  try {
    if(req.method!=='GET' && req.method!=='HEAD'){res.writeHead(405).end();return;}
    let url=decodeURIComponent(new URL(req.url,'http://127.0.0.1').pathname);
    const api = new URL(req.url, 'http://127.0.0.1');
    if (['/checkFile','/checkDir','/getFileList','/readFile','/readFileAsText'].includes(url)) {
      const relative = (api.searchParams.get('fileName') || api.searchParams.get('dir') || '').replace(/^\.\//,'').replace(/\/$/,'');
      const key = relative ? 'game/' + relative : 'game';
      const entries = Object.keys(manifest).filter(name => name.startsWith(key + '/')).map(name => name.slice(key.length+1));
      const file = Object.hasOwn(manifest,key);
      let data;
      if (url === '/getFileList') data = {files:entries.filter(name=>!name.includes('/')), folders:[...new Set(entries.filter(name=>name.includes('/')).map(name=>name.split('/')[0]))]};
      else if (url.startsWith('/check')) data = file ? 'file' : entries.length ? 'directory' : '';
      else if (file) { const bytes = fs.readFileSync(path.join(__dirname,key)); data = url === '/readFile' ? [...bytes] : bytes.toString('utf8'); }
      res.setHeader('Content-Type','application/json'); res.end(JSON.stringify({success:data !== undefined,data})); return;
    }
    if(url==='/')url='/index.html';
    const key='game'+url;
    if(!Object.hasOwn(manifest,key)){res.writeHead(404).end();return;}
    let data=fs.readFileSync(path.join(__dirname,key));
    if(url==='/game/config.json'){
      const cfg=JSON.parse(data);cfg.mode=manual.mode;cfg.extensions=['无名AI'];cfg.extension_无名AI_enable=true;cfg.extension_auto_import=false;cfg.plays=[];
      cfg.mode_config.global.player_number=manual.player_number; Object.assign(cfg.mode_config.identity,{player_number:manual.player_number,identity_mode:manual.identity_mode});
      data=Buffer.from(JSON.stringify(cfg));
    }
    res.setHeader('Content-Type',types[path.extname(url)]||'application/octet-stream');
    res.setHeader('Content-Security-Policy',"connect-src 'self' blob: data:; img-src 'self' blob: data:; media-src 'self' blob: data:; font-src 'self' data:; script-src 'self' 'unsafe-inline' 'unsafe-eval' blob: data:; style-src 'self' 'unsafe-inline' blob: data:");
    res.end(req.method==='HEAD'?undefined:data);
  }catch{res.writeHead(400).end();}
});
server.listen(0,'127.0.0.1',()=>console.log('Open in a fresh private window: http://127.0.0.1:'+server.address().port+'/index.html'));
