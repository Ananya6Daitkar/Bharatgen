import csv, io, json, os, sqlite3, hashlib, time, uuid, ssl, urllib.request, urllib.error
from pathlib import Path
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from engine import validate, analyse, analyse_mesh, validate_mesh, replay, regression
ROOT=Path(__file__).resolve().parent
os.environ.setdefault('PARAM2_ENDPOINT','https://api-3cf4b59f.bharatgen.com/v1/embeddings')
os.environ.setdefault('PARAM2_MODEL','param2-embedding')
os.environ.setdefault('PARAM2_FORMAT_CONFIRMED','openai')
os.environ.setdefault('PARAM2_API_VERIFIED','false')
# Minimal local environment reader. Never logs secrets.
if (ROOT/'.env').exists():
    for line in (ROOT/'.env').read_text().splitlines():
        if '=' in line and not line.lstrip().startswith('#'):
            k,v=line.split('=',1);os.environ.setdefault(k.strip(),v.strip().strip('"').strip("'"))
PORT=int(os.getenv('SAMEMARK_PORT', '8775'))
DB=ROOT/'data/samemark.sqlite'
DB.parent.mkdir(parents=True, exist_ok=True)
def db():
    c=sqlite3.connect(DB);c.row_factory=sqlite3.Row;return c
with db() as c:
    c.execute('CREATE TABLE IF NOT EXISTS runs(id TEXT PRIMARY KEY,parent TEXT,created REAL,question TEXT,result TEXT)')
    c.execute('CREATE TABLE IF NOT EXISTS reviews(id TEXT PRIMARY KEY,run TEXT,created REAL,mapping TEXT,reason TEXT,rows TEXT)')
    c.execute('CREATE TABLE IF NOT EXISTS vectors(hash TEXT PRIMARY KEY,vector TEXT)')

ALLOWED_ENDPOINT='https://api-3cf4b59f.bharatgen.com/v1/embeddings'
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ValueError('Model redirects are prohibited')

def api_tls_context():
    # Some python.org macOS installs have an empty default OpenSSL CA path.
    # Use the operating system CA bundle without disabling certificate checks.
    defaults=ssl.get_default_verify_paths()
    if defaults.cafile and Path(defaults.cafile).is_file():
        return ssl.create_default_context()
    for ca_file in ('/etc/ssl/cert.pem','/etc/ssl/certs/ca-certificates.crt'):
        if Path(ca_file).is_file():
            return ssl.create_default_context(cafile=ca_file)
    return ssl.create_default_context()

def embeddings(texts, bypass_cache=False):
    endpoint=os.getenv('PARAM2_ENDPOINT','');model=os.getenv('PARAM2_MODEL','');key=os.getenv('PARAM2_API_KEY','')
    if not endpoint or not model or not key:raise ValueError('Param 2 access is not configured. Save the endpoint, model and key in the local .env file.')
    if os.getenv('PARAM2_FORMAT_CONFIRMED')!='openai':raise ValueError('Confirm the event request format before enabling this adapter.')
    if endpoint!=ALLOWED_ENDPOINT or model!='param2-embedding':raise ValueError('Unapproved model endpoint or model')
    hashes=[hashlib.sha256(json.dumps([endpoint,model,t],ensure_ascii=False).encode()).hexdigest() for t in texts]
    known={};missing={};initially_cached=set()
    if bypass_cache:
        missing=dict(zip(hashes,texts))
    else:
        with db() as c:
            for h,t in zip(hashes,texts):
                row=c.execute('SELECT vector FROM vectors WHERE hash=?',(h,)).fetchone()
                if row:known[h]=json.loads(row['vector']);initially_cached.add(h)
                else:missing[h]=t
    if missing:
        req=urllib.request.Request(endpoint,data=json.dumps({'model':model,'input':list(missing.values())}).encode(),headers={'Content-Type':'application/json','Authorization':'Bearer '+key,'User-Agent':'SameMark/1.0'},method='POST')
        try:
            with urllib.request.build_opener(NoRedirect,urllib.request.HTTPSHandler(context=api_tls_context())).open(req,timeout=50) as response:data=json.load(response)
        except urllib.error.HTTPError as e:raise ValueError(f'Param 2 returned HTTP {e.code}. Check access and quota.') from None
        except Exception:raise ValueError('Param 2 request failed. Check the endpoint and network connection.') from None
        items=data.get('data',[])
        if len(items)!=len(missing) or sorted(x.get('index',-1) for x in items)!=list(range(len(missing))):raise ValueError('Unexpected response. No mappings were saved.')
        from engine import unit
        vv=[x['embedding'] for x in sorted(items,key=lambda x:x['index'])]
        for v in vv:unit(v)
        if len({len(v) for v in vv})!=1:raise ValueError('Inconsistent vector dimensions')
        with db() as c:
            for h,v in zip(missing,vv):
                known[h]=v
                if not bypass_cache:c.execute('INSERT OR REPLACE INTO vectors VALUES (?,?)',(h,json.dumps(v)))
    return [known[h] for h in hashes],{'new_texts':len(missing),'cached_texts':sum(h in initially_cached for h in hashes),'deduplicated_texts':len(texts)-len(set(hashes)),'model':model,'total_texts':len(texts),'input_scope':'options and stems'}

def run_mesh(item_id, versions):
    if not isinstance(item_id,str) or not item_id.strip() or len(item_id)>160:
        raise ValueError('Enter a shared exam item ID (160 characters maximum)')
    versions=validate_mesh(versions)
    texts=[]
    for version in versions:
        texts.extend(version['choices']);texts.append(version['stem'])
    vectors,meta=embeddings(texts)
    result=analyse_mesh(versions,vectors)
    result['item_id']=item_id.strip();result['model_call']=meta
    return result

sample={'id':'wind-01','lang_a':'English','lang_b':'Hindi','stem_a':'Which source generates electricity from moving air?','stem_b':'चलती हवा से कौन सा स्रोत बिजली पैदा करता है?','a':['Solar energy','Wind energy','Hydropower','Geothermal energy'],'b':['पवन ऊर्जा','सौर ऊर्जा','जलविद्युत','भू-तापीय ऊर्जा'],'mode':'shared','key_a':1,'key_b':1,'source':'SameMark illustrative practice question','stems_confirmed':False}
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args):pass
    def send(self,data,status=200,ctype='application/json'):
        body=(data if isinstance(data,bytes) else json.dumps(data,ensure_ascii=False).encode()) if ctype=='application/json' else data
        self.send_response(status);self.send_header('Content-Type',ctype+'; charset=utf-8');self.send_header('Content-Length',str(len(body)));self.send_header('Cache-Control','no-store');self.send_header('X-Content-Type-Options','nosniff');self.end_headers();self.wfile.write(body)
    def do_GET(self):
        if self.path=='/api/status':return self.send({'configured':all(os.getenv(k) for k in ['PARAM2_ENDPOINT','PARAM2_MODEL','PARAM2_API_KEY']) and os.getenv('PARAM2_FORMAT_CONFIRMED')=='openai' and os.getenv('PARAM2_API_VERIFIED')=='true','model':os.getenv('PARAM2_MODEL','Not configured'),'sample':sample})
        if self.path=='/api/history':
            with db() as c:r=[dict(x) for x in c.execute('SELECT * FROM runs ORDER BY created DESC')]
            return self.send(r)
        if self.path=='/api/audit':
            with db() as c:r=[dict(x) for x in c.execute('SELECT * FROM runs ORDER BY created')];reviews=[dict(x) for x in c.execute('SELECT * FROM reviews ORDER BY created')]
            return self.send({'runs':r,'reviews':reviews,'scope':'Draft review evidence, not certification'})
        name={'/replay':'replay.html','/':'index.html','/lab.js':'lab.js','/app.js':'app.js','/mesh.js':'mesh.js','/style.css':'style.css','/review-preview':'review-preview.html','/review-preview.js':'review-preview.js','/review-data.json':'review-data.json'}.get(self.path)
        if not name:return self.send({'error':'Not found'},404)
        types={'replay.html':'text/html','index.html':'text/html','lab.js':'application/javascript','app.js':'application/javascript','mesh.js':'application/javascript','style.css':'text/css','review-preview.html':'text/html','review-preview.js':'application/javascript','review-data.json':'application/json'}
        self.send((ROOT/'web'/name).read_bytes(),ctype=types[name])
    def do_POST(self):
        if self.headers.get('Origin') and self.headers['Origin'] not in (f'http://127.0.0.1:{PORT}',f'http://localhost:{PORT}'):return self.send({'error':'Origin rejected'},403)
        try:
            n=int(self.headers.get('Content-Length','0'))
            if n>200000:raise ValueError('Input too large')
            data=json.loads(self.rfile.read(n));rid=str(uuid.uuid4())
            if self.path=='/api/connect':
                key=data.get('key','').strip()
                if not key or len(key)>4096:raise ValueError('Enter a valid API key')
                os.environ['PARAM2_API_KEY']=key
                os.environ['PARAM2_API_VERIFIED']='false'
                embeddings(['SameMark Param 2 connection verification'],bypass_cache=True)
                os.environ['PARAM2_API_VERIFIED']='true'
                return self.send({'configured':True})
            if self.path=='/api/import':
                rows=list(csv.DictReader(io.StringIO(data['csv'].lstrip('\ufeff'))))
                if not rows or len(rows)>200:raise ValueError('Import between 1 and 200 questions')
                questions=[];seen=set()
                for i,row in enumerate(rows):
                    try:
                        q={k:row[k].strip() for k in ('id','lang_a','lang_b','stem_a','stem_b','mode')}
                        for side in ('a','b'):
                            q[side]=[row[side+str(j)].strip() for j in range(1,5)]
                            k=row.get('key_'+side,'').strip().upper()
                            if side=='b' and q['mode']=='shared' and not k:q['key_b']=q['key_a']
                            else:q['key_'+side]='ABCD'.index(k) if k in list('ABCD') else int(k)-1
                        q['source']=row.get('source','Imported CSV');q['stems_confirmed']=False
                        validate(q)
                        if q['id'] in seen:raise ValueError('Duplicate question ID')
                        seen.add(q['id']);questions.append(q)
                    except (KeyError,ValueError,AttributeError):raise ValueError(f'Invalid CSV row {i+2}. Check required fields, distinct IDs and keys A–D or 1–4.') from None
                return self.send({'questions':questions})
            if self.path=='/api/lab/simulate':
                from lab import simulate
                return self.send(simulate(data))
            if self.path=='/api/regression':
                with db() as c:
                    old=c.execute('SELECT question,result FROM runs WHERE id=?',(data.get('baseline'),)).fetchone()
                    new=c.execute('SELECT question,result FROM runs WHERE id=?',(data.get('revision'),)).fetchone()
                if not old or not new:raise ValueError('Choose two saved runs for regression review')
                oq=json.loads(old['question']);nq=json.loads(new['question'])
                if oq['id']!=nq['id']:raise ValueError('Both runs must use the same question ID')
                result=regression(json.loads(old['result']),json.loads(new['result']))
                result.update(question_id=oq['id'],baseline=data['baseline'],revision=data['revision'])
                return self.send(result)
            if self.path=='/api/analyse':
                q=data['question'];validate(q);vectors,meta=embeddings(q['a']+q['b']+[q['stem_a'],q['stem_b']]);result=analyse(q,vectors);result['model_call']=meta
                with db() as c:c.execute('INSERT INTO runs VALUES (?,?,?,?,?)',(rid,data.get('parent'),time.time(),json.dumps(q,ensure_ascii=False),json.dumps(result,ensure_ascii=False)))
                return self.send({'id':rid,'result':result})
            if self.path=='/api/mesh':
                return self.send(run_mesh(data.get('item_id'),data.get('versions')))
            if self.path=='/api/review':
                with db() as c:
                    row=c.execute('SELECT question FROM runs WHERE id=?',(data['run'],)).fetchone()
                    if not row:raise ValueError('Run not found')
                    if not data.get('reason','').strip():raise ValueError('Record the reason for your decision')
                    q=json.loads(row['question']);unresolved=-1 in data['mapping'];rr=[] if unresolved else replay(data['mapping'],q['key_a'],q['key_b'])
                    c.execute('INSERT INTO reviews VALUES (?,?,?,?,?,?)',(rid,data['run'],time.time(),json.dumps(data['mapping']),data['reason'],json.dumps(rr)))
                return self.send({'id':rid,'rows':rr,'unresolved':unresolved})
            return self.send({'error':'Not found'},404)
        except (ValueError,KeyError,TypeError) as e:return self.send({'error':str(e)},400)
        except Exception:return self.send({'error':'The operation failed. No automatic verdict is available.'},500)
if __name__=='__main__':
    server = ThreadingHTTPServer(('127.0.0.1',PORT),Handler)
    print(f'SameMark is running at http://127.0.0.1:{PORT}',flush=True)
    server.serve_forever()
