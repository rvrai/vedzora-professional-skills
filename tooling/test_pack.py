import json, os, tempfile, unittest, zipfile
from pathlib import Path
import pack

class PackTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(dir=Path(__file__).parent)
        self.addCleanup(self.tmp.cleanup)
        self.base=Path(self.tmp.name)
        self.root=self.base/'source'
        self.skill=self.root/'skills'/'audit-review'
        self.skill.mkdir(parents=True)
        self.card=self.skill/'SKILL.md'
        self.card.write_text('---\nname: audit-review\ndescription: Review test evidence when a reviewer requests it.\nlicense: MIT\nmetadata:\n  level: "senior"\n---\n# Review\nReturn evidence; ask for approval before external changes.\n')
        (self.root/'LICENSE').write_text('Synthetic test license only\n')
        (self.root/'catalog').mkdir()
        self.config=self.root/'catalog'/'bundles.json'
        self.cat={'name':'sample-skills','version':'0.1.0','description':'Test catalog','author':'Test','license':'MIT','repository':'https://github.com/test/sample','bundles':[{'id':'audit','description':'Test bundle','skills':['audit-review']}]}
        self.save()
        self.project=self.base/'project'; self.project.mkdir()
    def save(self): self.config.write_text(json.dumps(self.cat))
    def invalid(self):
        with self.assertRaises((pack.Error,ValueError)): pack.collect(self.root)
    def test_schema(self): self.assertIsNotNone(pack.get_schema())
    def test_build_reproducible(self):
        a=pack.build(self.root,self.base/'a'); b=pack.build(self.root,self.base/'b')
        self.assertEqual(pack.read_files(a),pack.read_files(b))
        paths=list((a/'archives').glob('*.zip')); self.assertEqual(len(paths),2)
        for p in paths:
            with zipfile.ZipFile(p) as z:
                self.assertIsNone(z.testzip())
                self.assertEqual(z.namelist(),sorted(z.namelist()))
                self.assertTrue(all(i.date_time==(1980,1,1,0,0,0) for i in z.infolist()))
        for row in (a/'archives'/'SHA256SUMS').read_text().splitlines():
            h,n=row.split('  '); self.assertEqual(pack.sha((a/'archives'/n).read_bytes()),h)
    def test_exact_skill_bytes(self):
        _,f=pack.payload(self.root)
        self.assertEqual(f['plugins/audit/skills/audit-review/SKILL.md'],self.card.read_bytes())
        p=json.loads(f['plugins/audit/plugin.json'])
        pack.get_schema().validate(p)
        self.assertEqual(p['version'],'0.1.0')
        self.assertEqual(len(json.loads(f['adapters/compatibility.json'])),13)
        self.assertFalse(json.loads(f['adapters/compatibility.json'])['codex']['native_install_tested'])
    def test_all_source_hashes(self):
        _,f=pack.payload(self.root)
        entries=json.loads(f['SOURCE-MANIFEST.json'])['files']
        self.assertEqual(len(entries),len(f)-1)
        for e in entries: self.assertEqual(pack.sha(f[e['path']]),e['sha256'])
    def test_install_dry_run(self):
        p=pack.install(self.root,self.project,'codex',['audit-review'])
        self.assertEqual(p,[str(self.project/'.agents/skills/audit-review')])
        self.assertFalse((self.project/'.agents').exists())
    def test_install_and_collision(self):
        pack.install(self.root,self.project,'claude-code',['audit-review'],True)
        p=self.project/'.claude/skills/audit-review/SKILL.md'
        self.assertEqual(p.read_bytes(),self.card.read_bytes())
        p.write_text('owner changed')
        with self.assertRaises(pack.Error): pack.install(self.root,self.project,'claude-code',['audit-review'],True)
        self.assertEqual(p.read_text(),'owner changed')
    def test_install_no_implicit_all(self):
        with self.assertRaises(pack.Error): pack.install(self.root,self.project,'codex',[])
    def test_install_unknown(self):
        with self.assertRaises(pack.Error): pack.install(self.root,self.project,'codex',['unknown'])
    def test_install_traversal(self):
        with self.assertRaises(pack.Error): pack.install(self.root,self.project,'codex',['../audit-review'])
    def test_install_wrong_provider(self):
        for target in ['orca','t3-code']:
            with self.assertRaises(pack.Error): pack.install(self.root,self.project,target,['audit-review'])
    def test_install_symlink(self):
        external=self.base/'elsewhere'; external.mkdir()
        (self.project/'.agents').symlink_to(external,target_is_directory=True)
        with self.assertRaises(pack.Error): pack.install(self.root,self.project,'codex',['audit-review'],True)
        self.assertFalse(any(external.iterdir()))
    def test_symlink_file(self):
        (self.skill/'references').mkdir()
        (self.skill/'references'/'outside.md').symlink_to(self.root/'LICENSE')
        self.invalid()
    def test_symlink_dir(self):
        (self.skill/'references').symlink_to(self.root/'catalog',target_is_directory=True)
        self.invalid()
    def test_hardlink(self):
        (self.skill/'references').mkdir()
        os.link(self.root/'LICENSE',self.skill/'references'/'outside.md')
        self.invalid()
    def test_duplicate_key(self):
        self.card.write_text('---\nname: audit-review\nname: audit-review\ndescription: x\n---\nbody')
        self.invalid()
    def test_aliases(self):
        self.card.write_text('---\nname: &x audit-review\ndescription: *x\n---\nbody')
        self.invalid()
    def test_mismatch(self):
        self.card.write_text('---\nname: wrong\ndescription: x\n---\nbody')
        self.invalid()
    def test_role_metadata_not_string(self):
        self.card.write_text('---\nname: audit-review\ndescription: x\nmetadata:\n  level: 2\n---\nbody')
        self.invalid()
    def test_unsupported_hook(self):
        (self.skill/'scripts').mkdir(); (self.skill/'scripts'/'autorun.py').write_text('print(1)')
        self.invalid()
    def test_secret(self):
        (self.skill/'references').mkdir(); (self.skill/'references'/'bad.txt').write_text('-----BEGIN PRIVATE KEY-----')
        self.invalid()
    def test_case_collision(self):
        (self.skill/'references').mkdir()
        (self.skill/'references'/'A.md').write_text('x')
        (self.skill/'references'/'a.md').write_text('x')
        self.invalid()
    def test_bad_license(self):
        self.card.write_text('---\nname: audit-review\ndescription: x\nlicense: Apache-2.0\n---\nbody')
        self.invalid()
    def test_unknown_skill(self):
        self.cat['bundles'][0]['skills']=['missing']; self.save(); self.invalid()
    def test_duplicate_skill(self):
        self.cat['bundles'][0]['skills']*=2; self.save(); self.invalid()
    def test_duplicate_bundle(self):
        self.cat['bundles']*=2; self.save(); self.invalid()
    def test_unbundled_skill(self):
        p=self.root/'skills'/'unbundled';p.mkdir();(p/'SKILL.md').write_text('---\nname: unbundled\ndescription: x\n---\nbody')
        self.invalid()
    def test_output_existing(self):
        with self.assertRaises(pack.Error): pack.build(self.root,self.project)
    def test_output_inside(self):
        with self.assertRaises(pack.Error): pack.build(self.root,self.root/'dist')
    def test_root_attribution_carried(self):
        p=self.root/'THIRD_PARTY_NOTICES.md';p.write_text('Synthetic attribution')
        _,f=pack.payload(self.root)
        self.assertEqual(f['THIRD_PARTY_NOTICES.md'],f['plugins/audit/THIRD_PARTY_NOTICES.md'])
    def test_bundle_readme_source_preserved(self):
        readme = "# Synthetic guidance\n\n" + "Review the structure and evidence. " * 10
        (self.root/'catalog'/'bundle-readmes.json').write_text(json.dumps({'audit':readme}))
        _,files=pack.payload(self.root)
        self.assertEqual(files['plugins/audit/README.md'],readme.encode())
        self.assertIn('catalog/bundle-readmes.json',files)
    def test_bundle_readme_invalid(self):
        for rows in ({'other':'a '*50},{'audit':'too short'},{'audit':'review this data '*40+'-----BEGIN PRIVATE KEY-----'}):
            (self.root/'catalog'/'bundle-readmes.json').write_text(json.dumps(rows))
            with self.assertRaises(pack.Error):pack.payload(self.root)
    def test_scoped_native_receipt(self):
        # Synthetic receipt tests conditional report shape, not an actual client run.
        _,f=pack.payload(self.root)
        path=self.root/'docs/verification/codex-native-install.json'
        path.parent.mkdir(parents=True)
        receipt={'release':'0.1.0','totalSkills':1,'missingPluginDenied':True,
          'modelInvocation':'Not Run','publicMarketplaceListed':False,'nativeClient':'synthetic fixture',
          'bundles':[{'bundle':'audit','install':'pass','skills':1,'exactFiles':1,
                      'skillFileHashes':{'audit-review/SKILL.md':pack.sha(self.card.read_bytes())},
                      'bundleManifestSha256':pack.sha(f['plugins/audit/plugin.json'])}]}
        path.write_text(json.dumps(receipt))
        _,fresh=pack.payload(self.root)
        rep=json.loads(fresh['adapters/compatibility.json'])
        self.assertTrue(rep['codex']['native_install_tested'])
        self.assertFalse(rep['codex']['invocation_tested'])
        self.assertFalse(rep['codex']['marketplace_listed'])
        self.assertFalse(rep['claude-code']['native_install_tested'])
        self.assertIn('verification/codex-native-install.json',fresh)
        # A source change cannot silently preserve a previous installation claim.
        self.card.write_text(self.card.read_text()+chr(10)+'Changed card.'+chr(10))
        with self.assertRaises(pack.Error): pack.payload(self.root)
    def test_denied_extension(self):
        (self.skill/'assets').mkdir(); (self.skill/'assets'/'payload.dat').write_text('x')
        self.invalid()
    def test_lexical_parent_traversal(self):
        with self.assertRaises(pack.Error): pack.no_links(self.project/'..')
    def test_duplicate_json_key(self):
        self.config.write_text('{"name":"same","name":"same"}')
        self.invalid()
    def test_bad_relative(self):
        for x in ['/bad','../bad','a/../b','a//b','a\\b','a:bad','a/CON.txt','a./b','a\x00b']:
            with self.subTest(x=x), self.assertRaises(pack.Error): pack.safe_rel(x)

if __name__=='__main__': unittest.main()
