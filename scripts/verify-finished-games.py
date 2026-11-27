#!/usr/bin/env python3
"""Verify published runtimes, editable templates and downloadable ZIPs agree."""
from pathlib import Path
import hashlib,json,re,zipfile
ROOT=Path(__file__).resolve().parents[1]
sha=lambda b:hashlib.sha256(b).hexdigest()
index=json.loads((ROOT/'finished-games.json').read_text());records=index['records']
assert len(records)==99 and len({r['taskId'] for r in records})==99
assert {b:sum(r['batch']==b for r in records) for b in index['batches']}==index['batches']
assert any(r['taskId']=='acupuncture_flick_125b' for r in records)
assert not any(r['taskId']=='acupuncture_friends_r2' for r in records)
required=['App.jsx','check.js','asset_manifest.json','cover.png','dist/game.html','dist/bundle.js','dist/game.config.json']
for r in records:
 template=ROOT/r['template'];runtime=ROOT/r['runtime'];archive=ROOT/r['zip']
 with zipfile.ZipFile(archive) as z:
  assert z.testzip() is None and set(required)<=set(z.namelist()),r['taskId']
  assert sha(archive.read_bytes())==r['zip_sha256']
  for name in z.namelist():
   assert not name.startswith('/') and '..' not in Path(name).parts
   assert not name.lower().endswith('.txt') and '.DS_Store' not in name and '__MACOSX' not in name
   if not name.endswith('/'):assert z.read(name)==(template/name).read_bytes(),(r['taskId'],name)
 assert sha((template/'App.jsx').read_bytes())==r['source_sha256']
 assert sha((template/'dist/bundle.js').read_bytes())==r['bundle_sha256']
 assert sha((template/'check.js').read_bytes())==r['check_sha256']
 assert sha((template/'cover.png').read_bytes())==r['cover_sha256']
 assert sha((runtime/'bundle.js').read_bytes())==r['bundle_sha256']
 assert sha((runtime/'cover.png').read_bytes())==r['cover_sha256']
 for p in (template/'dist').rglob('*'):
  if p.is_file():assert p.read_bytes()==(runtime/p.relative_to(template/'dist')).read_bytes()
 assert json.loads((template/'asset_manifest.json').read_text())['schema_version']==1
 assert 'playable' in json.loads((template/'dist/game.config.json').read_text())
 text=(template/'check.js').read_text();assert 'module.exports' in text and 'async' in text
 assert archive.stat().st_size<5*1024*1024
page=(ROOT/'review/index.html').read_text();games=json.loads(re.search(r'const games = (\[.*?\]);',page,re.S)[1]);assert {g['taskId'] for g in games}=={r['taskId'] for r in records}
registry=(ROOT/'review/italian-games.js').read_text();versions=json.loads(re.search(r'=\s*(\{.*\})\s*;',registry,re.S)[1]);assert set(versions)=={r['taskId'] for r in records}
for r in records:assert versions[r['taskId']]['revision']==r['bundle_sha256'][:12]
batch_js=(ROOT/'review/batch-downloads.js').read_text();batches=json.loads(re.search(r'=\s*(\{.*\})\s*;',batch_js,re.S)[1])
for batch,value in batches.items():
 info=value['languages']['it'];archive=ROOT/'review/downloads'/info['filename'];assert sha(archive.read_bytes())==info['sha256']
 expected={r['zip_sha256'] for r in records if r['batch']==batch}
 with zipfile.ZipFile(archive) as z:
  assert z.testzip() is None and len(z.namelist())==info['games']==len(expected)
  assert {sha(z.read(n)) for n in z.namelist()}==expected
for url in re.findall(r'(?:src|href)="(/review/[^"?]+\.(?:js|css))',page):assert (ROOT/url.lstrip('/')).exists(),url
assert '127.0.0.1' not in page and '54770' not in page
assert 'christmasMelody' not in (ROOT/'fyp/public/resource/playable-batch/tilt_christmas_cabin/bundle.js').read_text()
assert (ROOT/'fyp/public/resource/playable-batch/tilt_christmas_cabin/assets/audio/christmas-we-wish.mp3').is_file()
print(json.dumps({'ok':True,'games':99,'batches':index['batches'],'replaced125with125b':True,'sources_runtimes_covers_zips_match':True}))
