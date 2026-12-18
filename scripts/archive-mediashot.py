#!/usr/bin/env python3
"""Freeze a MediaShot documentation revision, including its assets.

Usage: python3 scripts/archive-mediashot.py VERSION DATE SUMMARY
Run before editing the current pages, and again after publishing a new revision.
Existing versions are immutable: the script refuses to overwrite them.
"""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from html import escape

root = Path(__file__).resolve().parents[1]
site = root / 'mediashot'
version, date, summary = sys.argv[1:]
if not re.fullmatch(r'\d+\.\d+', version):
    raise SystemExit('Version must use the form 2.0')
archive = site / 'versions' / version
if archive.exists():
    raise SystemExit(f'Version {version} already exists; choose a new version.')
archive.mkdir(parents=True)
files = ['index.html', 'privacy.html', 'style.css', 'site.js', 'icon.png']
original_hashes = {}
for name in files:
    data = (site / name).read_bytes()
    original_hashes[name] = hashlib.sha256(data).hexdigest()
    if name.endswith('.html'):
        text = re.sub(r'/mediashot/(?!versions/)', f'/mediashot/versions/{version}/', data.decode())
        text = text.replace('<head>', '<head>\n<meta name="robots" content="noindex, follow">', 1)
        notice = (f'<aside style="padding:16px;text-align:center;border-bottom:1px solid currentColor">'
                  f'Archived documentation version {escape(version)} · {escape(date)}. '
                  '<a href="/mediashot/">Current home page</a> · '
                  '<a href="/mediashot/privacy.html">Current privacy policy</a> · '
                  '<a href="/mediashot/versions/">Version history</a></aside>')
        text = text.replace('<body>', '<body>\n' + notice, 1)
        data = text.encode()
    (archive / name).write_bytes(data)
metadata = {'version': version, 'date': date, 'summary': summary,
            'source_commit_before_snapshot': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=root, text=True).strip(),
            'source_sha256': original_hashes}
(archive / 'version.json').write_text(json.dumps(metadata, indent=2) + '\n')
versions = [json.loads(p.read_text()) for p in (site / 'versions').glob('*/version.json')]
versions.sort(key=lambda v: tuple(map(int, v['version'].split('.'))), reverse=True)
items = '\n'.join(f'''<section class="doc-section version-entry">
<h2>Version {escape(v['version'])}</h2><p><time datetime="{escape(v['date'])}">{escape(v['date'])}</time></p>
<p>{escape(v['summary'])}</p><p><a href="/mediashot/versions/{v['version']}/">Home page</a> · <a href="/mediashot/versions/{v['version']}/privacy.html">Privacy policy</a></p>
</section>''' for v in versions)
(site / 'versions' / 'index.html').write_text(f'''<!DOCTYPE html>
<html lang="en" class="no-js"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Documentation version history – MediaShot</title><link rel="icon" href="/mediashot/icon.png?v=1.3"><link rel="stylesheet" href="/mediashot/style.css"></head>
<body><header class="topbar"><a class="brand" href="/mediashot/"><img src="/mediashot/icon.png?v=1.3" alt="">MediaShot</a></header>
<main><section class="doc-hero"><h1>Version history</h1><p class="tagline">Previous home pages and privacy policies, kept together.</p></section>
<p>These are documentation revisions, independent of app version numbers. The original pages published before versioning are preserved as version 1.0. Archived pages describe the app at that time and may no longer reflect its current behavior.</p>
<p><a href="/mediashot/">Current home page</a> · <a href="/mediashot/privacy.html">Current privacy policy</a></p>
{items}</main><footer>© 2026 Mehdi Bahreini Nejad</footer></body></html>\n''')
print(f'Archived documentation {version}: {archive}')
