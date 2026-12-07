"""Run with Python 3 and authenticated gh. Pass --apply to publish new repositories."""
import argparse
import json
from pathlib import Path
import subprocess

OWNER = "darthackerarth"
ROOT = Path(__file__).resolve().parents[1] / "designs"
BRANCH = "docs/initial-design"


def api(path, payload=None, method=None):
    cmd = ["gh", "api", path]
    if method:
        cmd.extend(["--method", method])
    if payload is not None:
        cmd.extend(["--input", "-"])
    output = subprocess.check_output(cmd, text=True, input=json.dumps(payload) if payload is not None else None)
    return json.loads(output) if output else {}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    if api("user")["login"] != OWNER:
        raise SystemExit("Expected GitHub account " + OWNER)
    existing = set(subprocess.check_output(["gh", "api", "--paginate", "user/repos?affiliation=owner&per_page=100", "--jq", ".[].full_name"], text=True).lower().splitlines())
    for project in json.loads((ROOT / "projects.json").read_text()):
        name = project["name"]
        full = OWNER + "/" + name
        if full in existing:
            print("Skip existing", full, flush=True)
            continue
        entries = [{"path": file, "type": "blob", "mode": "100644", "content": (ROOT / name / file).read_text()} for file in ("README.md", "README.pt-BR.md", "LICENSE")]
        print("Create public repository and design PR" if args.apply else "Dry run", full, flush=True)
        if not args.apply:
            continue
        # GitHub rejects a concurrent or existing name. Never adopt an existing repo.
        created = api("user/repos", {"name": name, "description": project["description"], "private": False, "auto_init": True})
        if created["full_name"] != full or created["private"]:
            raise RuntimeError("Unexpected repository identity")
        prefix = "repos/" + full
        base = created["default_branch"]
        parent = api(prefix + "/commits/" + base)
        tree = api(prefix + "/git/trees", {"base_tree": parent["commit"]["tree"]["sha"], "tree": entries})
        commit = api(prefix + "/git/commits", {"message": "docs: propose bilingual lab design", "tree": tree["sha"], "parents": [parent["sha"]]})
        api(prefix + "/git/refs", {"ref": "refs/heads/" + BRANCH, "sha": commit["sha"]})
        pr = api(prefix + "/pulls", {"title": "docs: propose " + name + " design", "base": base, "head": BRANCH, "body": "Review the proposed architecture and acceptance scenario.\n\nRevisar a arquitetura proposta e o cenário de aceitação."})
        print(pr["html_url"], flush=True)
        api(prefix + "/topics", {"names": project["topics"]}, "PUT")
        if api(prefix + "/pulls/" + str(pr["number"]))["state"] != "open":
            raise RuntimeError("PR verification failed")


if __name__ == "__main__":
    main()
