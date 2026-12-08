#!/usr/bin/env python3
from sys import stderr, argv
def nope():
	from sys import exit
	print('%s: [waylay|boon|story|summon] <import files>' % argv[0], file=stderr)
	exit()
try:
	ctype = argv[1]
	files = argv[2:]
except IndexError:
	nope()
if ctype not in ("waylay","boon","story","summon"):
	nope()
del nope

from pathlib import Path
from lib.func import slugify
import tomlkit

for fn in files:
	with open(fn, encoding='utf-8') as f:
		for line in f:
			line = line.split()
			if line[:1] != ["#"] or len(line) < 2:
				continue
			title = " ".join(line[1:])
			if len(title) > 255:
				print(f"Skipping {fn}: title too long ({len(title)} chars).", file=stderr)
				continue
			out_path = Path("card") / ctype / f"{slugify(title)}.toml"
			if out_path.exists():
				print(f"Skipping {fn}: {out_path} already exists.", file=stderr)
				continue
			doc = tomlkit.document()
			doc["title"] = title
			doc["xp"] = doc["txtsize"] = doc["ttlsize"] = 0
			doc["special"] = False
			doc.add("content", tomlkit.string("", multiline=True))
			out_path.write_text(tomlkit.dumps(doc), encoding='utf-8')
			print(f"Generated {out_path}")
