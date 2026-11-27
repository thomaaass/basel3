"""Build the focused total-credit paper, figure and self-contained blog."""
from pathlib import Path
import shutil
import subprocess
import sys
import fitz

ROOT=Path(__file__).resolve().parent
subprocess.run([sys.executable,'analysis/analyse.py'],cwd=ROOT,check=True)
tectonic=shutil.which('tectonic') or str(ROOT/'.tools/tectonic')
if not Path(tectonic).is_file():
    raise SystemExit('Tectonic is required; install it or put it in .tools/tectonic.')
with (ROOT/'analysis/compile_output.txt').open('w') as log:
    subprocess.run([tectonic,'--keep-logs','paper.tex'],cwd=ROOT,stdout=log,
                   stderr=subprocess.STDOUT,check=True)
with fitz.open(ROOT/'paper.pdf') as pdf:
    pages=len(pdf)
html=(ROOT/'blog.template.html').read_text().replace('{{PAGES}}',str(pages))
(ROOT/'blog.html').write_text(html)
subprocess.run([sys.executable,'analysis/validate.py'],cwd=ROOT,check=True)
print(f'Built paper.pdf ({pages} pages) and blog.html')

# Copy the two outputs to the project folder, with the blog's links pointing at their new places.
TOP=ROOT.parents[1]
shutil.copyfile(ROOT/'paper.pdf',TOP/'lending_paper.pdf')
top_html=html.replace('href="paper.pdf"','href="lending_paper.pdf"')
for folder in ('analysis','tables'):
    top_html=top_html.replace(f'href="{folder}/',f'href="build/lending/{folder}/')
(TOP/'lending_blog.html').write_text(top_html)
