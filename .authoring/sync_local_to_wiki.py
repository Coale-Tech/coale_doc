"""Sync this repo's local clone into a Wiki 3 (frappe/wiki `develop`) Space.

Wiki's own GitHub sync does one API call per file (about 2,800 here) and needs a
token for a private repo. This runs the same sync engine (wiki.wiki.git_sync) but
swaps its four GitHub fetchers for reads from the local git clone, so it needs no
network, no token and no GitHub App, and finishes in minutes.

    cd /home/<user>/frappe-bench
    git -C /home/<user>/coale_docs pull
    echo 'exec(open("/home/<user>/coale_docs/.authoring/sync_local_to_wiki.py").read(), globals()); run("/home/<user>/coale_docs")' \
        | bench --site <site> console

Pass public=True to run() to publish the space to anonymous visitors (adds a Guest Read role).
Re-running syncs only what changed (the clone's HEAD sha is compared with the last sync).
"""

import subprocess

import frappe

REPO = "Coale-Tech/coale_doc"  # stored on the Space; used only for "edit on GitHub" links


def run(root, route="docs", space_name="CoaleTech Documentation", branch="main", public=False):
	import wiki.wiki.git_sync as gs

	def git(*args, binary=False):
		out = subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True).stdout
		return out if binary else out.decode("utf-8")

	def head_sha(repo, br, token=None):
		return git("rev-parse", "HEAD").strip()

	def tree(repo, ref, token=None):
		entries = []
		for line in git("ls-tree", "-r", "-z", ref).split("\0"):
			if not line:
				continue
			meta, path = line.split("\t", 1)
			_mode, kind, sha = meta.split()
			if kind == "blob":
				entries.append({"path": path, "type": "blob", "sha": sha})
		return entries

	def blob_bytes(repo, sha, token=None):
		return git("cat-file", "blob", sha, binary=True)

	def blob_text(repo, sha, token=None):
		return blob_bytes(repo, sha).decode("utf-8")

	if git("status", "--porcelain", "--untracked-files=no").strip():
		print("Warning: clone has uncommitted changes; only committed content (HEAD) is synced.")

	name = frappe.db.get_value("Wiki Space", {"route": route})
	if name:
		space = frappe.get_doc("Wiki Space", name)
		if not space.git_synced:
			frappe.throw(f"Wiki Space '{route}' exists and is not git-synced (cannot be toggled). Pass another route=.")
		space.repo_full_name, space.branch = REPO, branch
		space.save(ignore_permissions=True)
	else:
		space = frappe.get_doc(
			{
				"doctype": "Wiki Space",
				"space_name": space_name,
				"route": route,
				"git_synced": 1,
				"repo_full_name": REPO,
				"branch": branch,
			}
		).insert(ignore_permissions=True)
	# Wiki 3 serves a space to logged-in users only unless it is published and has a Guest role row.
	if public:
		space.is_published = 1
		if not any(r.role == "Guest" for r in space.roles):
			space.append("roles", {"role": "Guest", "permission_level": "Read"})
		space.save(ignore_permissions=True)
	frappe.db.commit()

	patched = {
		"_fetch_head_sha": head_sha,
		"_fetch_tree": tree,
		"_fetch_blob": blob_text,
		"_fetch_blob_bytes": blob_bytes,
	}
	original = {k: getattr(gs, k) for k in patched}
	for k, fn in patched.items():
		setattr(gs, k, fn)
	try:
		gs.sync_space(space.name, token="local")
	finally:
		for k, fn in original.items():
			setattr(gs, k, fn)
	frappe.db.commit()

	status, error = frappe.db.get_value("Wiki Space", space.name, ["last_sync_status", "last_sync_error"])
	log = frappe.get_all(
		"Wiki Git Sync Log",
		{"wiki_space": space.name},
		["status", "created_count", "updated_count", "deleted_count"],
		order_by="creation desc",
		limit=1,
	)
	print(f"Space {route}: {status} {log[0] if log else ''}")
	if error:
		print(error)
