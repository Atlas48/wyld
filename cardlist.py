#!/usr/bin/env uv run
from pathlib import Path
from sys import stderr
from functools import partial

root=Path('build')
scan=root/'card'
head="""<!DOCTYPE html>
<html>
<head>
<title>Template List</title>
<style>
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:1rem}
.grid img{max-width:100%;height:auto;display:block}
</style>
</head>
<body>
"""
foot="</body>\n</html>"

def wrap(s1,s2):
	return f"<{s1}>{s2}</{s1}>"
def img(s):
	return '<img src="%s" />'%s
def a(*args):
	return '<a href="%s">%s</a>'%args
h1=partial(wrap,"h1")

if not root.exists():
	print("Can't run yet, need the build dir to exist.",file=stderr)
	exit(2)
if not root.is_dir():
	print("Despite prior warnings, something is blocking the way of the build dir.", file=stderr)
	exit(2)

f=(root/"index.html").open('w')
pr=partial(print,file=f)
f.write(head)
for i in scan.iterdir():
	if i.name.endswith('html') or not i.is_dir():
		continue
	print(i)
	pr(h1(i.name.capitalize()))
	pr('<div class="grid">')
	for ii in i.iterdir():
		print(ii)
		pr(a(ii.relative_to(root),f"{ii.name}<br>{img(ii.relative_to(root))}"))
	pr('</div>')
f.write(foot)
f.close()
