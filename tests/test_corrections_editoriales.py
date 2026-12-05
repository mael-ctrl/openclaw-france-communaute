"""Contrats pérennes : unittest discover -s tests -p test_corrections_editoriales.py.
Aucun réseau, aucun accès aux archives privées, aucune publication.
"""
import copy, html, json, re, sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'engine'))
import construction

class NotesCorrection(unittest.TestCase):
 def article(self):
  return {'slug':'exemple','titre':'Exemple','chapo':'Chapeau','html':'<h2 id="texte">Texte</h2><p>Document.</p>','date':'2026-11-02T08:05:23+00:00','tags':[],'sources':[], 'correction':{'date_controle':'2026-12-05T09:00:00+01:00','note':'Erreur <script> & précision.', 'original_sha256':'a'*64, 'preparation':'Hermes Agent — réécriture assistée par IA'}}
 def test_note_visible_echappee_et_nonmutation(self):
  a=self.article(); before=copy.deepcopy(a); doc=construction.page_article(a,[])
  self.assertIn('id="correction-editoriale"',doc)
  self.assertIn(html.escape(a['correction']['note'],quote=True),doc)
  self.assertIn(a['date'],doc); self.assertIn(a['correction']['date_controle'],doc)
  self.assertEqual(a,before); self.assertNotIn('Aucun fait inventé',doc)
 def test_notes_invalides_refusees(self):
  for key,value in [('date_controle','2026-12-05'),('date_controle','2026-12-05T09:00:00'),('date_controle','2020-01-01T00:00:00+00:00'),('original_sha256','bad'),('note',''),('note',123),('preparation',''),('extra','inconnu')]:
   with self.subTest(key=key,value=value):
    a=self.article(); a['correction'][key]=value
    with self.assertRaises(ValueError): construction.page_article(a,[])
 def test_note_nulle_ou_mauvais_type_refuse(self):
  for value in (None,{},'texte',False):
   with self.subTest(value=value):
    a=self.article(); a['correction']=value
    with self.assertRaises(ValueError): construction.page_article(a,[])
 def test_article_sans_correction_inchange(self):
  a=self.article(); del a['correction']; doc=construction.page_article(a,[])
  self.assertNotIn('id="correction-editoriale"',doc)
  self.assertIn('Aucun fait inventé',doc)

class CorpsCorriges(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.identities=json.loads((ROOT/'tests/fixtures/corrections-identites.json').read_text())
 def bodies(self):
  for x in self.identities: yield x,json.loads((ROOT/x['path']).read_text())
 def test_trois_identites_historiques_et_ancres(self):
  self.assertEqual(len(self.identities),3)
  for old,a in self.bodies():
   for k in ('slug','date','pivot','gen'): self.assertEqual(a[k],old[k])
   self.assertEqual(a['correction']['original_sha256'],old['sha256'])
   doc=construction.page_article(a,[])
   self.assertIn('rel="canonical" href="https://communaute-ia.fr/articles/'+a['slug']+'/"',doc)
   for anchor in old['anchors']: self.assertIn('id="'+anchor+'"',doc)
   ids=re.findall(r'\bid="([^"]+)"',doc); self.assertEqual(len(ids),len(set(ids)))
 def test_correction_et_ia_dans_les_trois_pages(self):
  for old,a in self.bodies():
   doc=construction.page_article(a,[])
   self.assertIn('id="correction-editoriale"',doc)
   self.assertIn('IA',a['correction']['preparation'])
   self.assertIn(html.escape(a['correction']['note'],quote=True),doc)
   self.assertNotIn('"dateModified"',doc); self.assertNotIn('"datePublished"',doc)
   self.assertNotIn('Aucun fait inventé',doc)
 def test_trois_sommaires_natifs_compatibles(self):
  for old,a in self.bodies():
   with self.subTest(slug=a['slug']):
    self.assertIn('<details class="sommaire-article">',construction.page_article(a,[]))
 def test_sources_presentees_sans_faux_faits(self):
  for old,a in self.bodies():
   doc=construction.page_article(a,[])
   for s in a['sources']: self.assertIn(html.escape(s['url'],quote=True),doc)
   if 'gemini-' in a['slug']:
    for t in ('0,07 dollar','720p','30 %','70 jours','rumeur','pas les résultats'): self.assertIn(t,a['html'])
   if 'riemann-' in a['slug']:
    for t in ('Alpöge','Masullo','GRH','problèmes','ni compilé Lean'): self.assertIn(t,a['html'])
   if 'proton-' in a['slug']:
    for t in ('deux engagements','démenti','causalité','pas un audit'): self.assertIn(t,a['html'])
    self.assertNotIn('crée l’addiction',a['titre'])

if __name__=='__main__': unittest.main(verbosity=2)
