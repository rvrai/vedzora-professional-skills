"""Offline source-only skills packaging. No external execution or network."""
from __future__ import annotations
import argparse, hashlib, json, os, re, shutil, stat, tempfile, zipfile
from pathlib import Path, PurePosixPath
import jsonschema
import yaml

SCHEMA_URI='https://agent-plugins.org/schemas/1.0.0/plugin.schema.json'
SCHEMA_SHA='0a4aad95ce337878ad38802ebf0daa3fde76abe3f65400c86bcbb1ec0b3ab883'
ID=re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*\Z')
VER=re.compile(r'(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)(?:-[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?\Z')
SECRET=re.compile(rb'-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{20,}|AKIA[A-Z0-9]{16}|sk-(?:proj-)?[A-Za-z0-9_-]{35,}')
# Project-relative locations; no user-home writes. None means provider-specific.
TARGETS={
'claude-code':('.claude/skills','native plugin + skill folders','https://code.claude.com/docs/en/plugins/create-marketplace'),
'codex':('.agents/skills','portable plugin + skill folders','https://developers.openai.com/plugins/build/plugins'),
'cursor':('.cursor/skills','legacy plugin adapter + skill folders','https://cursor.com/blog/marketplace'),
'gemini-cli':('.gemini/skills','Gemini extension + skill folders (transition; native client pending)','https://geminicli.com/docs/extensions/releasing/'),
'github-copilot':('.github/skills','portable plugin + skill folders','https://docs.github.com/en/copilot/reference/plugin-and-marketplace-reference'),
'antigravity':('.agents/skills','portable plugin + skill folders','https://antigravity.google/docs/build-plugins/'),
'kiro':('.kiro/skills','native skill folders; no marketplace claim','https://kiro.dev/docs/skills/'),
'opencode':('.opencode/skills','native skill folders; no plugin claim','https://opencode.ai/docs/skills/'),
'autohand-code':('.autohand/skills','native skill folders; no plugin claim','https://docs.autohand.ai/working-with-autohand-code/agent-skills'),
'orca':(None,'underlying provider or shared Agent Skills importer; no Orca UI plugin claim','https://orca.dev/docs/cli/skills'),
'capy':('.agents/skills','portable plugin or skill folders; import in app','https://docs.capy.ai/plugins'),
't3-code':(None,'underlying provider skills only; no T3 native plugin claim','https://t3.codes/docs/tools'),
'vs-code':('.github/skills','Copilot portable plugin or skill folders; not VSIX','https://code.visualstudio.com/docs/agent-customization/agent-plugins'),
}
class Error(ValueError): pass
def demand(ok,msg):
    if not ok: raise Error(msg)
def sha(data): return hashlib.sha256(data).hexdigest()
def safe_id(s): return isinstance(s,str) and 1<=len(s)<=64 and bool(ID.fullmatch(s))
def no_links(path:Path):
    # Check lexical path, not a resolved path that has hidden symlinks.
    demand('..' not in path.parts,'lexical parent traversal refused')
    p=path.absolute()
    for x in [*reversed(p.parents),p]:
        demand(not x.is_symlink(),f'symlink path refused: {x}')
    return p
def safe_rel(p):
    demand(isinstance(p,str) and p and not re.search(r'[\\:\x00-\x1f]',p) and not p.startswith('/'),f'unsafe relative path {p!r}')
    parts=p.split('/')
    demand(all(x and x not in {'.','..'} and not x.endswith((' ','.')) for x in parts),f'unsafe relative path {p!r}')
    for part in parts:
        demand(not re.fullmatch(r'(?:CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])(?:\..*)?',part,re.I),f'nonportable path {p!r}')
    return PurePosixPath(p)
def unique_pairs(pairs):
    d={}
    for k,v in pairs:
        demand(k not in d,f'duplicate JSON key {k}')
        d[k]=v
    return d
def read_json(p):
    return json.loads(no_links(p).read_text('utf-8'),object_pairs_hook=unique_pairs)
def dump(v): return (json.dumps(v,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode()
class StrictLoader(yaml.SafeLoader):
    def compose_node(self,parent,index):
        demand(not self.check_event(yaml.AliasEvent),'YAML aliases forbidden')
        return super().compose_node(parent,index)
    def construct_mapping(self,node,deep=False):
        result={}
        for k,v in node.value:
            key=self.construct_object(k,deep=deep)
            demand(isinstance(key,str) and key not in result,'duplicate or non-string YAML key')
            result[key]=self.construct_object(v,deep=deep)
        return result
def read_files(root):
    no_links(root); demand(root.is_dir(),f'not directory: {root}')
    result={}; paths=set()
    for cur,dirs,files in os.walk(root,followlinks=False):
        for d in dirs:
            p=Path(cur)/d
            demand(not p.is_symlink(),f'symlink directory refused: {p}')
            rel=p.relative_to(root).as_posix()
            safe_rel(rel)
            demand(rel.casefold() not in paths,'case-insensitive path collision')
            paths.add(rel.casefold())
        for f in files:
            p=Path(cur)/f
            st=p.lstat()
            demand(stat.S_ISREG(st.st_mode) and st.st_nlink==1,f'nonregular or hardlinked file: {p}')
            rel=p.relative_to(root).as_posix()
            safe_rel(rel); demand(rel.casefold() not in paths,'case-insensitive path collision')
            paths.add(rel.casefold())
            demand(st.st_size<=2_000_000,f'oversize file: {p}')
            data=p.read_bytes()
            demand(not SECRET.search(data),f'secret-like content blocked: {p}')
            result[rel]=data
    return result
def skill_id_check(name,files):
    demand(safe_id(name),f'invalid skill ID {name!r}')
    demand('SKILL.md' in files,'missing SKILL.md')
    for p in files:
        parts=p.split('/')
        demand((p in {'SKILL.md','LICENSE','NOTICE','README.md'} or (len(parts)>1 and parts[0] in {'references','examples','assets','evals'})) and not any(x.startswith('.') for x in parts),f'not approved source-only skill path: {p}')
        demand(p in {'LICENSE','NOTICE'} or Path(p).suffix.lower() in {'.md','.txt','.json','.yaml','.yml','.csv','.png','.jpg','.jpeg','.webp'},f'file type is not approved: {p}')
        demand(not p.lower().endswith(('.exe','.dll','.so','.sh','.ps1','.bat','.cmd','.py','.js','.mjs','.ts','.jar','.zip','.tar','.gz','.docx','.pdf','.pem','.key','.p12','.pfx','.html','.svg')),f'executable, archive or sensitive asset refused: {p}')
    text=files['SKILL.md'].decode('utf-8')
    demand(len(text)<=100_000,'oversize skill card')
    lines=text.splitlines()
    demand(lines and lines[0]=='---','missing YAML frontmatter')
    try: end=lines.index('---',1)
    except ValueError: raise Error('unterminated frontmatter')
    demand(end<=100,'frontmatter too large')
    h=yaml.load('\n'.join(lines[1:end]),Loader=StrictLoader)
    demand(isinstance(h,dict),'frontmatter must be mapping')
    demand(set(h)<= {'name','description','license','compatibility','metadata'},f'unsupported frontmatter keys in {name}')
    demand(h.get('name')==name,'skill folder and name mismatch')
    d=h.get('description')
    demand(isinstance(d,str) and 0<len(d.strip())<=1024 and len(d)<=1024,'invalid skill description')
    demand(any(line.strip() for line in lines[end+1:]),'empty skill body')
    if 'compatibility' in h: demand(isinstance(h['compatibility'],str) and len(h['compatibility'])<=500,'invalid compatibility')
    if 'license' in h: demand(isinstance(h['license'],str) and h['license'].strip(),'invalid license')
    if 'metadata' in h: demand(isinstance(h['metadata'],dict) and all(isinstance(v,str) for v in h['metadata'].values()),'metadata values must be strings')
    return h
def collect(root):
    root=no_links(root); cat=read_json(root/'catalog/bundles.json')
    demand(isinstance(cat,dict) and set(cat)=={'name','version','description','author','license','repository','bundles'},'invalid bundle catalog keys')
    demand(safe_id(cat['name']) and isinstance(cat['version'],str) and VER.fullmatch(cat['version']),'invalid project name or SemVer')
    demand(all(isinstance(cat[k],str) and cat[k].strip() for k in ['description','author','license','repository']),'empty project metadata')
    demand(re.fullmatch(r'https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+',cat['repository']) is not None,'repository must be GitHub HTTPS URL')
    license_path=no_links(root/'LICENSE')
    demand(license_path.is_file(),'missing root LICENSE')
    license_data=license_path.read_bytes()
    demand(license_data.strip() and not SECRET.search(license_data),'invalid LICENSE')
    skillroot=no_links(root/'skills')
    demand(skillroot.is_dir(),'missing skills')
    allskills={}
    for p in sorted(skillroot.iterdir()):
        demand(p.is_dir() and not p.is_symlink(),'skills directory contains unexpected entries')
        files=read_files(p); meta=skill_id_check(p.name,files)
        if meta.get('license',cat['license'])!=cat['license']:
            demand('LICENSE' in files,'non-root license requires per-skill LICENSE')
        allskills[p.name]=files
    demand(allskills,'empty skills catalog')
    seen=set(); used=set()
    demand(isinstance(cat['bundles'],list) and cat['bundles'],'no declared bundles')
    for b in cat['bundles']:
        demand(isinstance(b,dict) and set(b)=={'id','description','skills'},'invalid bundle keys')
        demand(safe_id(b['id']) and b['id'] not in seen,'duplicate or invalid bundle ID')
        seen.add(b['id'])
        demand(isinstance(b['description'],str) and b['description'].strip(),'missing bundle description')
        ids=b['skills']
        demand(isinstance(ids,list) and ids and all(safe_id(x) for x in ids) and len(set(ids))==len(ids),'invalid or duplicate bundle skill IDs')
        demand(set(ids)<=allskills.keys(),'unknown skill in bundle')
        used.update(ids)
    demand(used==allskills.keys(),'unbundled canonical skills')
    return cat,allskills,license_data
def get_schema():
    p=Path(__file__).with_name('plugin.schema.json')
    data=p.read_bytes(); demand(sha(data)==SCHEMA_SHA,'official schema pin mismatch')
    schema=json.loads(data); demand(schema.get('$id')==SCHEMA_URI,'schema identity mismatch')
    jsonschema.Draft202012Validator.check_schema(schema)
    return jsonschema.Draft202012Validator(schema)
def payload(root):
    cat,skills,lic=collect(root); validator=get_schema()
    f={'LICENSE':lic,'catalog/bundles.json':dump(cat)}; portable=[]
    for name in ('NOTICE','NOTICE.md','THIRD_PARTY.md','THIRD_PARTY_NOTICES.md','ATTRIBUTION.md','PROVENANCE.md','CONTRIBUTING.md','SECURITY.md','README.md'):
        path=no_links(root/name)
        if path.exists():
            st=path.lstat()
            demand(stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_size<=2_000_000,f'unsafe root documentation: {name}')
            bs=path.read_bytes(); demand(not SECRET.search(bs),f'secret-like content blocked in {name}'); f[name]=bs
    readmes={}
    readme_path=no_links(root/'catalog/bundle-readmes.json')
    if readme_path.exists():
        st=readme_path.lstat()
        demand(stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_size<=500_000,'unsafe bundle README catalog')
        readmes=read_json(readme_path)
        demand(isinstance(readmes,dict) and set(readmes)=={b['id'] for b in cat['bundles']},'bundle README catalog must match bundles')
        for ident, value in readmes.items():
            demand(isinstance(value,str) and 40<=len(value.split()) and len(value.encode())<=32000,'invalid bundle README length')
            demand(not SECRET.search(value.encode()),'secret-like content blocked in bundle README')
        f['catalog/bundle-readmes.json']=dump(readmes)
    claude=[]; cursor=[]; codex=[]; copilot=[]
    for id,files in skills.items():
        for p,bs in files.items(): f[f'skills/{id}/{p}']=bs
    for b in sorted(cat['bundles'],key=lambda b:b['id']):
        id=b['id']; base=f'plugins/{id}'
        core={'name':id,'version':cat['version'],'description':b['description'],'author':{'name':cat['author']},'repository':cat['repository'],'license':cat['license']}
        plugin={'$schema':SCHEMA_URI,**core}
        validator.validate(plugin)
        plugin['extensions']={'com.openai':{'interface':{'displayName':id.replace('-',' ').title(),'shortDescription':b['description'][:120],'longDescription':b['description'],'developerName':cat['author'],'category':'Productivity'}}}
        validator.validate(plugin)
        f[base+'/plugin.json']=dump(plugin)
        # Portable manifest is authoritative. Legacy manifests stay declarative and isolated.
        for native in ['.claude-plugin','.cursor-plugin']:
            f[f'{base}/{native}/plugin.json']=dump(core)
        # OpenAI portable extension supersedes legacy fallback when present;
        # preserve fallback for clients that only understand .codex-plugin.
        f[f'{base}/.codex-plugin/plugin.json']=dump({**core,'skills':'./skills/','interface':plugin['extensions']['com.openai']['interface']})
        f[base+'/gemini-extension.json']=dump({'name':id,'version':cat['version'],'description':b['description']})
        f[base+'/LICENSE']=lic
        if id in readmes: f[base+'/README.md']=readmes[id].encode()
        for notice in ('NOTICE','NOTICE.md','THIRD_PARTY.md','THIRD_PARTY_NOTICES.md','ATTRIBUTION.md','PROVENANCE.md'):
            if notice in f: f[f'{base}/{notice}']=f[notice]
        for skill in b['skills']:
            for p,bs in skills[skill].items(): f[f'{base}/skills/{skill}/{p}']=bs
        entry={'name':id,'source':f'./{base}','description':b['description']}
        claude.append(entry); cursor.append(entry); copilot.append(entry)
        codex.append({'name':id,'source':{'source':'local','path':f'./{base}'},'policy':{'installation':'AVAILABLE','authentication':'ON_INSTALL'},'category':'Productivity'})
        portable.append({'id':id,'skills':sorted(b['skills'])})
    f['.claude-plugin/marketplace.json']=dump({'name':cat['name'],'owner':{'name':cat['author']},'plugins':claude})
    f['.cursor-plugin/marketplace.json']=dump({'name':cat['name'],'owner':{'name':cat['author']},'plugins':cursor})
    f['.agents/plugins/marketplace.json']=dump({'name':cat['name'],'plugins':codex})
    f['.github/plugin/marketplace.json']=dump({'name':cat['name'],'owner':{'name':cat['author']},'plugins':copilot})
    # Root Gemini extension installs the full catalog only when explicitly chosen;
    # per-bundle manifests above are the recommended selective installs.
    f['gemini-extension.json']=dump({'name':cat['name'],'version':cat['version'],'description':cat['description']})
    report={k:{'project_skill_path':v[0], 'mechanism':v[1],'official_docs':v[2],
               'documentation_verified':True,'package_static_validation':'portable core schema validated; legacy shape generated from docs' if k in {'claude-code','codex','cursor','gemini-cli','github-copilot','antigravity','capy','vs-code'} else 'skill path adapter only',
               'native_install_tested':False,'invocation_tested':False,'marketplace_listed':False} for k,v in TARGETS.items()}
    # The build itself never runs a native client. Optionally carry an explicit,
    # scoped receipt only if it matches every generated bundle and installed skill file.
    receipt_path=root/'docs/verification/codex-native-install.json'
    if receipt_path.exists():
        receipt=read_json(receipt_path)
        demand(isinstance(receipt,dict),'native receipt must be an object')
        demand(receipt.get('release')==cat['version'] and receipt.get('totalSkills')==len(skills)
               and receipt.get('missingPluginDenied') is True and receipt.get('modelInvocation')=='Not Run'
               and receipt.get('publicMarketplaceListed') is False,'stale or invalid native receipt')
        rows=receipt.get('bundles',[])
        demand(isinstance(rows,list) and len(rows)==len(cat['bundles']) and all(isinstance(r,dict) and isinstance(r.get('bundle'),str) for r in rows),'native receipt bundle mismatch')
        row_map={r['bundle']:r for r in rows}
        demand(len(row_map)==len(rows),'duplicate native receipt bundle')
        for b in cat['bundles']:
            ident=b['id']; row=row_map.get(ident,{})
            actual={f'{s}/{p}':sha(data) for s in b['skills'] for p,data in skills[s].items()}
            demand(row.get('install')=='pass' and row.get('skills')==len(b['skills']) and row.get('exactFiles')==len(actual)
                and row.get('skillFileHashes')==actual and row.get('bundleManifestSha256')==sha(f[f'plugins/{ident}/plugin.json']),
                f'native receipt mismatch for {ident}')
        demand(isinstance(receipt.get('nativeClient'),str) and 0<len(receipt['nativeClient'])<128 and not any(c in receipt['nativeClient'] for c in '\r\n'),'missing/invalid native client version')
        report['codex']['native_install_tested']=True
        report['codex']['native_install_scope']='Recorded isolated local marketplace receipt; exact bundle manifests/skill files validated, no invocation or directory listing.'
        report['codex']['native_client_version']=receipt['nativeClient']
        f['verification/codex-native-install.json']=dump(receipt)
    f['adapters/compatibility.json']=dump(report)
    doc=['# Compatibility','', 'Static packaging is not native installation, live invocation or marketplace approval.', 'This build runs no client or model. Any local native installation evidence is recorded separately. Use a selected bundle or one selected skill.','']
    for k,v in report.items():
        state=('Native local install: recorded exact-package pass ('+v['native_client_version']+'); invocation not run; public listing not verified.') if v['native_install_tested'] else 'Native install/invocation/listing: untested/not listed.'
        doc += [f"## {k}",v['mechanism'],f"Project path: {v['project_skill_path'] or 'use underlying provider installation'}",v['official_docs'],state,'']
    f['COMPATIBILITY.md']='\n'.join(doc).encode()
    f.setdefault('README.md',('# '+cat['name']+'\n\n'+cat['description']+'\n\nSelect a bundle under plugins/ or one skill under skills/. See COMPATIBILITY.md. No hooks or MCP servers. Marketplace listing has not been verified.\n').encode())
    f['SOURCE-MANIFEST.json']=dump({'version':cat['version'],'schema':SCHEMA_URI,'schema_sha256':SCHEMA_SHA,'license':cat['license'],'bundles':portable,'files':[{ 'path':p,'sha256':sha(bs)} for p,bs in sorted(f.items())]})
    return cat,f
def zip_bytes(path,files):
    with zipfile.ZipFile(path,'x',compression=zipfile.ZIP_STORED) as z:
        for p,bs in sorted(files.items()):
            safe_rel(p); zi=zipfile.ZipInfo(p,(1980,1,1,0,0,0)); zi.create_system=3
            zi.external_attr=0o100644<<16
            z.writestr(zi,bs)
def build(root,out):
    root=no_links(root); out=no_links(out)
    demand(not out.exists() and out.parent.is_dir(),'output must be new directory with existing parent')
    demand(root!=out and root not in out.parents and out not in root.parents,'output must be outside canonical source')
    cat,files=payload(root)
    temp=Path(tempfile.mkdtemp(prefix='.build-',dir=out.parent))
    try:
        for p,bs in sorted(files.items()):
            path=temp/'tree'/p; path.parent.mkdir(parents=True,exist_ok=True); path.write_bytes(bs)
        archives=temp/'archives'; archives.mkdir()
        release=f"{cat['name']}-{cat['version']}"
        zip_bytes(archives/(release+'.zip'),files)
        for b in cat['bundles']:
            prefix=f"plugins/{b['id']}/"
            bundle={p[len(prefix):]:bs for p,bs in files.items() if p.startswith(prefix)}
            bundle['PACKAGE-MANIFEST.json']=dump({'version':cat['version'],'files':[{ 'path':p,'sha256':sha(bs)} for p,bs in sorted(bundle.items())]})
            zip_bytes(archives/f"{b['id']}-{cat['version']}.zip",bundle)
        sums=''.join(f"{sha(p.read_bytes())}  {p.name}\n" for p in sorted(archives.glob('*.zip')))
        (archives/'SHA256SUMS').write_text(sums,encoding='utf-8',newline='\n')
        demand(not out.exists(),'output appeared during build')
        temp.rename(out)
    finally:
        if temp.exists(): shutil.rmtree(temp)
    return out
def install(root,project,target,selected,apply=False):
    cat,skills,_=collect(root)
    project=no_links(project)
    demand(project.is_dir(),'project directory must already exist')
    demand(project!=Path(project.anchor) and project!=Path.home().absolute(),'project must not be filesystem root or user home')
    demand(target in TARGETS and TARGETS[target][0],'target requires underlying provider or app-specific import')
    demand(selected and len(set(selected))==len(selected),'explicit unique skill selection required')
    demand(all(safe_id(s) and s in skills for s in selected),'unknown skill selection')
    dest=project/TARGETS[target][0]
    no_links(dest)
    for skill in selected:
        p=dest/skill; no_links(p); demand(not p.exists(),f'collision: {p}')
    plan=[str(dest/s) for s in selected]
    if not apply: return plan
    demand(not (project==no_links(root) or project in no_links(root).parents or no_links(root) in project.parents),'install project must be separate from source tree')
    created=[]
    try:
        dest.mkdir(parents=True,exist_ok=True)
        no_links(dest)
        for skill in selected:
            p=dest/skill; no_links(p); p.mkdir(exist_ok=False); created.append(p)
            for rel,bs in skills[skill].items():
                q=p/rel; no_links(q); q.parent.mkdir(parents=True,exist_ok=True)
                no_links(q)
                with q.open('xb') as fh: fh.write(bs)
    except Exception:
        # Only rollback our freshly-created trees; never touch collisions.
        for p in reversed(created): shutil.rmtree(p)
        raise
    return plan
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',type=Path,required=True)
    sp=ap.add_subparsers(dest='cmd',required=True)
    b=sp.add_parser('build'); b.add_argument('--out',type=Path,required=True)
    sp.add_parser('validate')
    i=sp.add_parser('install'); i.add_argument('--project',type=Path,required=True); i.add_argument('--target',choices=TARGETS,required=True); i.add_argument('--skill',action='append',required=True); i.add_argument('--apply',action='store_true')
    args=ap.parse_args()
    try:
        if args.cmd=='validate':
            cat,files=payload(args.root); print(f"Static validation passed: {len(cat['bundles'])} bundles, {len(files)} generated files")
        elif args.cmd=='build': print(build(args.root,args.out))
        else:
            print(('Applied' if args.apply else 'Dry run')+': '+json.dumps(install(args.root,args.project,args.target,args.skill,args.apply)))
    except (Error,ValueError,OSError,yaml.YAMLError,jsonschema.ValidationError) as e: ap.exit(2,f"Refused: {e}\n")
if __name__=='__main__': main()
