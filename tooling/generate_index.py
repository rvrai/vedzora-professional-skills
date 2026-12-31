"""Generate a deterministic, searchable index from canonical skill cards."""
import argparse,json,pathlib,hashlib,yaml
from pack import collect
def generate(root):
    cat,skills,_=collect(root); records=[]; lines=['# Skill index','','Choose the narrowest workflow that matches your task. This index describes authored skills; not a claim of behavior verification.','']
    for b in cat['bundles']:
        lines += ['## '+b['id'].replace('-',' ').title(), b['description'],'']
        for ident in b['skills']:
            data=skills[ident]['SKILL.md']; t=data.decode(); meta=yaml.safe_load(t.split('---',2)[1])
            r={'id':ident,'description':meta['description'],'bundle':b['id'],'card':'skills/'+ident+'/SKILL.md','sha256':hashlib.sha256(data).hexdigest(),'fixtureFiles':sorted(p for p in skills[ident] if p.startswith('evals/')),'verification':'authored; inspect release evidence for actual validation'}
            records.append(r)
            desc=' '.join(meta['description'].split())
            lines.append(f"- [{ident}](../skills/{ident}/SKILL.md): {desc}")
        lines.append('')
    if len(records)!=len(skills): raise ValueError('index requires each skill exactly once in catalogue')
    return (json.dumps({'version':cat['version'],'count':len(records),'skills':records},indent=2,ensure_ascii=False)+'\n').encode(),('\n'.join(lines)+'\n').encode()
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=pathlib.Path,default=pathlib.Path('.'));p.add_argument('--check',action='store_true');a=p.parse_args()
    for name,data in zip(('catalog/skills.json','docs/SKILL_INDEX.md'),generate(a.root)):
        f=a.root/name
        if a.check:
            if not f.is_file() or f.read_bytes()!=data: raise SystemExit('Index drift: '+name)
        else:
            f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(data)
    print('Catalog index verified' if a.check else 'Catalog index generated')
if __name__=='__main__': main()
