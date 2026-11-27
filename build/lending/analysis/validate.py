"""Check deliverable integrity and source accounting, not empirical identification."""
from pathlib import Path
import csv
import hashlib
import json
import re
from urllib.parse import unquote
import fitz
from bs4 import BeautifulSoup

ROOT=Path(__file__).resolve().parents[1]
with fitz.open(ROOT/'paper.pdf') as doc:
    pdftext='\n'.join(page.get_text(sort=True) for page in doc)
    pages=len(doc)
    assert pages>=10
    assert all(len(p.get_text().strip())>30 for p in doc)
    assert '\ufffd' not in pdftext
    links=sum(len(p.get_links()) for p in doc)
tex=(ROOT/'paper.tex').read_text()
citations=set()
for block in re.findall(r'\\cite\w*\{([^}]+)\}',tex): citations.update(block.split(','))
bib=set(re.findall(r'\\bibitem(?:\[[^\]]+\])?\{([^}]+)\}',tex))
assert citations<=bib, citations-bib
log=(ROOT/'paper.log').read_text(errors='replace')
for pattern in [r'Overfull \\hbox',r'Overfull \\vbox',r'Citation .* undefined',
                r'Reference .* undefined',r'Missing character:']:
    assert not re.search(pattern,log),pattern

html=(ROOT/'blog.html').read_text()
assert '{{' not in html
soup=BeautifulSoup(html,'html.parser')
ids=[node['id'] for node in soup.select('[id]')]
assert len(ids)==len(set(ids))
for a in soup.select('a[href]'):
    href=a['href']
    if href.startswith('#'): assert href[1:] in ids,href
    elif not href.startswith(('https:','http:','mailto:')):
        assert (ROOT/unquote(href.split('#')[0])).is_file(),href
assert all(img.get('alt') for img in soup.select('img'))
assert all(img['src'].startswith('data:image/') for img in soup.select('img'))
assert 'concentration' not in soup.get_text().lower()
assert 'concentration' not in pdftext.lower()
assert '19-country' not in pdftext.lower()
assert f'{pages} pages' in soup.get_text()

manifest=list(csv.DictReader((ROOT/'sources/manifest.csv').open()))
for row in manifest:
    p=ROOT/'sources'/row['filename']
    assert p.is_file(),p
    assert hashlib.sha256(p.read_bytes()).hexdigest()==row['sha256'],p
results=json.loads((ROOT/'analysis/results.json').read_text())
assert round(results['lee']['replacement_pct'],1)==90.5
assert round(results['corbae']['replacement_pct'],1)==94.3
report=dict(pdf_pages=pages,pdf_words=len(pdftext.split()),pdf_links=links,
            cited_references=len(citations),bibliography_entries=len(bib),
            blog_words=len(soup.get_text(' ',strip=True).split()),
            verified_source_files=len(manifest),
            checks='Numerical accounting, source hashes, citations, local links, image references where present, no omitted-topic material or PDF overflow passed.')
(ROOT/'analysis/validation.json').write_text(json.dumps(report,indent=2)+'\n')
(ROOT/'analysis/paper_extracted.txt').write_text(pdftext)
print(json.dumps(report,indent=2))
