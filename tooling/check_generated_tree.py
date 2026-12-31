"""Verify every expected generated distribution file is byte-identical in repo."""
import hashlib,json,pathlib,sys,zipfile
def run(repo,build):
    root=pathlib.Path(repo).resolve(); build=pathlib.Path(build).resolve()
    tree=build/'tree'; files=sorted(p for p in tree.rglob('*') if p.is_file())
    manifest=json.loads((tree/'SOURCE-MANIFEST.json').read_text())
    assert len(manifest['files'])==len(files)-1, 'incomplete manifest'
    for p in files:
        rel=p.relative_to(tree); target=root/rel
        assert target.is_file() and not target.is_symlink(), f'missing: {rel}'
        assert p.read_bytes()==target.read_bytes(), f'generated distribution drift: {rel}'
    for item in manifest['files']:
        p=tree/item['path']
        assert hashlib.sha256(p.read_bytes()).hexdigest()==item['sha256'], f'invalid digest: {p}'
    checks=0
    for line in (build/'archives/SHA256SUMS').read_text().splitlines():
        digest,name=line.split('  ',1); archive=build/'archives'/name
        assert hashlib.sha256(archive.read_bytes()).hexdigest()==digest, f'archive digest: {name}'
        with zipfile.ZipFile(archive) as z:
            assert z.testzip() is None, f'corrupt archive: {name}'
        checks+=1
    print(f'{len(files)} generated repo files byte-identical; {checks} archives verified')
if __name__=='__main__':
    if len(sys.argv)!=3: raise SystemExit('usage: check_generated_tree.py REPOSITORY BUILD_OUTPUT')
    run(*sys.argv[1:])
