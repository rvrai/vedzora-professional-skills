"""Exercise a local built marketplace with Codex, without model calls or normal profile writes."""
from __future__ import annotations
import argparse,hashlib,json,os,pathlib,shutil,subprocess,tempfile
def file_hashes(root):
    return {p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob('*') if p.is_file() and not p.is_symlink()}
def native_install(tree, binary):
    tree=tree.resolve(); catalog=json.loads((tree/'catalog/bundles.json').read_text())
    market=catalog['name']; version=catalog['version']
    with tempfile.TemporaryDirectory(prefix='vedzora-codex-proof-') as path:
        o=pathlib.Path(path); h=o/'home'; ch=o/'codex'; h.mkdir(); ch.mkdir()
        env={k:v for k,v in os.environ.items() if k in ('PATH','LANG','LC_ALL','SYSTEMROOT','WINDIR','TMPDIR','TEMP','TMP')}
        env.update(HOME=str(h),USERPROFILE=str(h),CODEX_HOME=str(ch),XDG_CONFIG_HOME=str(h/'.config'))
        def cli(*args,ok=True):
            r=subprocess.run([binary,*args],cwd=o,env=env,capture_output=True,text=True,timeout=30)
            if ok and r.returncode!=0: raise RuntimeError('native plugin command failed: '+str(r.returncode)+' '+r.stderr[:300])
            if not ok: return r
            return r.stdout
        cli_version=cli('--version').strip()
        added=json.loads(cli('plugin','marketplace','add',str(tree),'--json'))
        assert added['marketplaceName']==market and not added['alreadyAdded']
        items=json.loads(cli('plugin','list','--marketplace',market,'--available','--json'))
        assert not items['installed'] and {p['name'] for p in items['available']}=={b['id'] for b in catalog['bundles']}
        rows=[]
        for b in catalog['bundles']:
            ident=b['id']; record=json.loads(cli('plugin','add',f'{ident}@{market}','--json'))
            cache=pathlib.Path(record['installedPath']).resolve()
            assert cache.is_relative_to(ch.resolve()), 'unexpected install location'
            E=tree/'plugins'/ident/'skills'; A=cache/'skills'
            expected=file_hashes(E); actual=file_hashes(A)
            assert expected==actual, 'installed skill bytes differ: '+ident
            skill_count=len(list(A.glob('*/SKILL.md')))
            assert skill_count==len(b['skills'])
            rows.append({'bundle':ident,'skills':skill_count,'exactFiles':len(expected),
                'bundleManifestSha256':hashlib.sha256((tree/'plugins'/ident/'plugin.json').read_bytes()).hexdigest(),
                'skillFileHashes':expected,'install':'pass'})
        def listed():
            return json.loads(cli('plugin','list','--marketplace',market,'--json'))['installed']
        before=listed()
        assert len(before)==len(rows) and all(x['installed'] and x['enabled'] for x in before)
        neg=cli('plugin','add','nonexistent-negative-fixture@'+market,'--json',ok=False)
        assert neg.returncode!=0 and listed()==before, 'unknown bundle affected installation state'
        return {'nativeClient':cli_version,'release':version,'mode':'isolated local marketplace, no model invocation',
                'bundles':rows,'totalSkills':sum(x['skills'] for x in rows),'missingPluginDenied':True,
                'modelInvocation':'Not Run','publicMarketplaceListed':False}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--tree',required=True,type=pathlib.Path);p.add_argument('--out',required=True,type=pathlib.Path);a=p.parse_args()
    if a.out.exists(): raise SystemExit('Receipt path already exists; choose fresh path.')
    binary=shutil.which('codex')
    if not binary: raise SystemExit('Codex executable unavailable; no native claims.')
    result=native_install(a.tree,binary)
    with a.out.open('x',encoding='utf-8') as f: json.dump(result,f,indent=2);f.write('\n')
    print(f"Native local install PASS: {len(result['bundles'])} bundles, {result['totalSkills']} skills")
if __name__=='__main__': main()
