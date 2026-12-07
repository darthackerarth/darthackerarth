"""Preview profile metadata edits. Use --apply with an authorized GitHub CLI session."""
import argparse

from publish import OWNER, api


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    account = api("user")
    if account["login"] != OWNER:
        raise SystemExit("Unexpected GitHub account")
    repo = f"repos/{OWNER}/{OWNER}"
    bio = "Computer Networks student at SENAI | Network engineering, systems administration and cloud | Full stack development at Space — Technology & Innovation"
    description = "Arthur Moreira’s bilingual portfolio of networking projects, systems administration and engineering lab designs."
    current_topics = api(repo + "/topics")["names"]
    topics = sorted(set(current_topics) | {"networking", "systems-administration", "portfolio"})
    changes = [
        ("user", "bio", bio, "PATCH"),
        (repo, "description", description, "PATCH"),
        (repo + "/topics", "names", topics, "PUT"),
    ]
    for endpoint, key, value, method in changes:
        if api(endpoint).get(key) == value:
            continue
        print(endpoint, key, value, flush=True)
        if args.apply:
            api(endpoint, {key: value}, method)
            if api(endpoint).get(key) != value:
                raise SystemExit("Verify setting on GitHub: " + key)


if __name__ == "__main__":
    main()
