"""Distribution réelle en octets, sans exécuter Docker/OpenClaw ni installer."""
from pathlib import Path
import hashlib, importlib.util, io, os, struct, subprocess, sys, tempfile, unittest, zipfile
ROOT=Path(__file__).resolve().parents[1]
DL=Path(os.environ.get('KIT_OPENCLAW_DL',ROOT/'sites/openclaw-france/dl'))
BASE=Path(os.environ['KIT_BASELINE_DL']) if 'KIT_BASELINE_DL' in os.environ else None
TARGET='scripts/mise-a-jour.sh'

def local_record(data,info):
    p=info.header_offset
    n,e=struct.unpack_from('<HH',data,p+26)
    return data[p:p+30+n+e+info.compress_size]

class DistributionTest(unittest.TestCase):
    def test_all_members_equal_sources_and_checksums(self):
        data=(DL/'kit-openclaw.zip').read_bytes()
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            self.assertIsNone(z.testzip())
            names=[i.filename for i in z.infolist()]
            self.assertEqual(len(names),len(set(names)))
            self.assertEqual(set(names),{str(p.relative_to(DL/'kit-openclaw')) for p in (DL/'kit-openclaw').rglob('*') if p.is_file()})
            for i in z.infolist(): self.assertEqual(z.read(i),(DL/'kit-openclaw'/i.filename).read_bytes(),i.filename)
        for line in (DL/'SHA256SUMS.txt').read_text().splitlines():
            digest,name=line.split('  ')
            self.assertEqual(hashlib.sha256((DL/name).read_bytes()).hexdigest(),digest,name)

    def load_generator(self):
        p=ROOT/'outils/aligner_zip_openclaw.py'
        self.assertTrue(p.is_file(),'Générateur ZIP déterministe absent')
        spec=importlib.util.spec_from_file_location('aligner_zip',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

    def test_deterministic_generation_preserves_all_other_records(self):
        m=self.load_generator()
        baseline=BASE or DL
        # Le générateur est volontairement lié à la préimage publiée, pas réutilisable sur une archive quelconque.
        original=(baseline/'kit-openclaw.zip').read_bytes()
        script=(DL/'kit-openclaw'/TARGET).read_bytes()
        generated=m.replace_member(original,TARGET,script)
        self.assertEqual(generated,m.replace_member(original,TARGET,script))
        with zipfile.ZipFile(io.BytesIO(original)) as a, zipfile.ZipFile(io.BytesIO(generated)) as b:
            self.assertEqual(a.namelist(),b.namelist());self.assertEqual(a.comment,b.comment)
            for ai,bi in zip(a.infolist(),b.infolist()):
                self.assertEqual(b.read(bi),script if ai.filename==TARGET else a.read(ai))
                if ai.filename!=TARGET:
                    self.assertEqual(local_record(original,ai),local_record(generated,bi),ai.filename)
                    for field in ('date_time','compress_type','flag_bits','CRC','file_size','compress_size','extra','comment','create_system','create_version','extract_version','volume','internal_attr','external_attr'):
                        self.assertEqual(getattr(ai,field),getattr(bi,field),(ai.filename,field))

    def test_generator_cli_requires_exact_preimages_and_new_output(self):
        m=self.load_generator()
        if BASE is None:
            # Après intégration la préimage historique n'est plus distribuée : fixture du CLI construite avec constantes + refus uniquement.
            baseline=DL
        else: baseline=BASE
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)/'new'
            cmd=[sys.executable,'-B',str(ROOT/'outils/aligner_zip_openclaw.py'),'--baseline',str(baseline),'--script',str(DL/'kit-openclaw'/TARGET),'--output',str(out)]
            p=subprocess.run(cmd,capture_output=True,text=True)
            if BASE:
                self.assertEqual(p.returncode,0,p.stderr)
                self.assertEqual((out/'kit-openclaw.zip').read_bytes(),(DL/'kit-openclaw.zip').read_bytes())
                self.assertNotEqual(subprocess.run(cmd,capture_output=True).returncode,0)
            else: self.assertNotEqual(p.returncode,0)
            bad=Path(tmp)/'bad.sh';bad.write_text('mutated')
            cmd[cmd.index('--script')+1]=str(bad);cmd[-1]=str(Path(tmp)/'refused')
            self.assertNotEqual(subprocess.run(cmd,capture_output=True).returncode,0)
            self.assertFalse((Path(tmp)/'refused').exists())

    def test_invalid_archive_and_missing_member_are_refused(self):
        m=self.load_generator()
        with self.assertRaises((ValueError,zipfile.BadZipFile)):m.replace_member(b'not a zip',TARGET,b'hello')
        baseline=BASE or DL
        with self.assertRaises(ValueError):m.replace_member((baseline/'kit-openclaw.zip').read_bytes(),'missing',b'hello')

if __name__=='__main__':unittest.main()
