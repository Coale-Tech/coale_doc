"""Import this repo into a Frappe v15 site running Wiki 2.x (frappe/wiki `master`).

Wiki 2.x has no GitHub sync (that is Wiki 3 / Frappe v16), so this one-way importer
does the same job: one Wiki Space per application, one sidebar group per section,
one Wiki Page per markdown file, screenshots uploaded as public Files.
Safe to re-run: pages are matched by route, images by file name + content hash.

    cd /home/<user>/frappe-bench
    echo 'exec(open("/home/<user>/coale_docs/.authoring/import_to_wiki_v15.py").read(), globals()); run("/home/<user>/coale_docs")' \
        | bench --site <site> console
"""

import hashlib
import posixpath
import re
from pathlib import Path

import frappe
import yaml

ROOT_ROUTE = "docs"
FRONT = re.compile(r"\A\ufeff?---[ \t]*\r?\n(.*?)\r?\n---[ \t]*\r?\n?", re.S)
LINK = re.compile(r"(!?\[[^\]]*\]\()\s*(<[^>]+>|[^)\s]+)((?:\s+[^)]*)?\))")


def run(root, apps=None):
	root = Path(root)
	# Wiki queues a search-index rebuild on every page save; do it once at the end.
	import importlib

	saved = []
	for name in ("wiki_page", "search"):
		try:
			mod = importlib.import_module(f"wiki.wiki.doctype.wiki_page.{name}")
		except ImportError:
			continue
		if hasattr(mod, "build_index_in_background"):
			saved.append((mod, mod.build_index_in_background))
			mod.build_index_in_background = lambda: None
	try:
		app_dirs = sorted(d for d in root.iterdir() if d.is_dir() and not d.name.startswith(".") and (d / "README.md").exists())
		if apps:
			app_dirs = [d for d in app_dirs if d.name in apps]
		pages = {}  # repo-relative posix path -> dict(title, order, route, body, section)
		for app in app_dirs:
			for f in sorted(app.rglob("*.md")):
				pages[f.relative_to(root).as_posix()] = _read(root, f)
		pages["README.md"] = _read(root, root / "README.md") if (root / "README.md").exists() else None
		pages = {k: v for k, v in pages.items() if v}

		images = {}
		for key, page in pages.items():
			page["content"] = _rewrite(root, key, page["body"], pages, images)
			_upsert_page(page)

		for app in app_dirs:
			_upsert_space(app.name, {k: v for k, v in pages.items() if k.startswith(app.name + "/")})
		if "README.md" in pages:
			_upsert_space(None, {"README.md": pages["README.md"]})
		frappe.db.commit()
	finally:
		for mod, fn in saved:
			mod.build_index_in_background = fn
	if saved:
		saved[-1][1]()
	print(f"Imported {len(pages)} pages, {len(images)} images.")


def _read(root, f):
	text = f.read_text(encoding="utf-8")
	meta = {}
	if m := FRONT.match(text):
		meta = yaml.safe_load(m.group(1)) or {}
		text = text[m.end():]
	rel = f.relative_to(root).as_posix()
	parts = rel[:-3].split("/")
	if parts[-1].lower() == "readme":
		parts = parts[:-1]
	route = "/".join([ROOT_ROUTE, *parts]) if parts else ROOT_ROUTE
	return {
		"title": str(meta.get("title") or f.stem.replace("-", " ").title()),
		"order": int(meta.get("order") or 1000),
		"route": route,
		"body": text,
		"is_landing": f.name.lower() == "readme.md",
		"section": f.parent.relative_to(root).parts[1] if len(f.relative_to(root).parts) > 2 else None,
	}


def _rewrite(root, key, body, pages, images):
	base = posixpath.dirname(key)

	def sub(m):
		prefix, target, tail = m.groups()
		target = target.strip("<>")
		if re.match(r"^(?:[a-z][a-z0-9+.-]*:|#|/)", target, re.I):
			return m.group(0)
		path, _, anchor = target.partition("#")
		resolved = posixpath.normpath(posixpath.join(base, path))
		if prefix.startswith("!"):
			if (root / resolved).is_file():
				target = images.get(resolved) or images.setdefault(resolved, _upload(root / resolved, resolved))
			return f"{prefix}{target}{tail}"
		if resolved in pages:
			target = "/" + pages[resolved]["route"] + (f"#{anchor}" if anchor else "")
		return f"{prefix}{target}{tail}"

	return LINK.sub(sub, body)


def _upload(path, resolved):
	name = resolved.replace("/images/", "-").replace("/", "-")  # coale-fleet/images/x.png -> coale-fleet-x.png
	data = path.read_bytes()
	digest = hashlib.md5(data).hexdigest()
	if url := frappe.db.get_value("File", {"file_name": name, "is_private": 0, "content_hash": digest}, "file_url"):
		return url
	return frappe.get_doc(
		{"doctype": "File", "file_name": name, "content": data, "is_private": 0}
	).insert(ignore_permissions=True).file_url


def _upsert_page(p):
	fields = {"title": p["title"], "content": p["content"], "published": 1, "allow_guest": 1}
	if name := frappe.db.get_value("Wiki Page", {"route": p["route"]}):
		doc = frappe.get_doc("Wiki Page", name)
		if doc.content == fields["content"] and doc.title == fields["title"]:
			p["name"] = name
			return
		doc.update_page(fields["title"], fields["content"], "Re-imported from coale_docs")
	else:
		doc = frappe.get_doc({"doctype": "Wiki Page", "route": p["route"], **fields}).insert(ignore_permissions=True)
	p["name"] = doc.name


def _upsert_space(app, pages):
	route = ROOT_ROUTE if app is None else f"{ROOT_ROUTE}/{app}"
	groups = {}
	for p in pages.values():
		label = "Overview" if p["section"] is None else p["section"].replace("-", " ").title()
		groups.setdefault(label, []).append(p)
	order = lambda ps: min((q["order"] for q in ps if q["is_landing"]), default=1000)  # noqa: E731
	rows = []
	for label, ps in sorted(groups.items(), key=lambda kv: (kv[0] != "Overview", order(kv[1]), kv[0])):
		ps.sort(key=lambda q: (not q["is_landing"], q["order"], q["title"]))
		rows += [{"parent_label": label, "wiki_page": q["name"]} for q in ps]

	name = frappe.db.get_value("Wiki Space", {"route": route})
	space = frappe.get_doc("Wiki Space", name) if name else frappe.new_doc("Wiki Space")
	space.route = route
	space.space_name = (pages[f"{app}/README.md"]["title"] if app else "Documentation")
	space.set("wiki_sidebars", rows)
	space.save(ignore_permissions=True)
