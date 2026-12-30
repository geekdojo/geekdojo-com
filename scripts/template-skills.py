"""Write or check the exact built-in skill list from a local template revision."""
import argparse
import json
from pathlib import Path
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    parser.add_argument("revision", help="full reviewed template commit")
    parser.add_argument("--write", action="store_true", help="replace the site inventory")
    args = parser.parse_args()

    def git(*cmd):
        return subprocess.check_output(["git", *cmd], cwd=args.checkout, text=True).strip()

    if len(args.revision) != 40 or git("rev-parse", "--verify", "--end-of-options", args.revision + "^{commit}") != args.revision:
        parser.error("Specify the full template commit SHA")
    root = "plugins/geekdojo-ai-os/skills/"
    paths = git("ls-tree", "-r", "--name-only", args.revision, "--", root).splitlines()
    names = sorted(p.split("/")[-2] for p in paths if p.endswith("/SKILL.md") and p.count("/") == 4)
    if not names:
        parser.error("No built-in skills found")
    target = Path(__file__).resolve().parents[1] / "data/ai_os_inventory.json"
    data = {"repository": "geekdojo/geekdojo-ai-os-template", "commit": args.revision, "skills": names}
    if args.write:
        target.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    elif json.loads(target.read_text(encoding="utf-8")) != data:
        parser.error("Inventory does not match the template revision")
    print(f"{len(names)} built-in skills at {args.revision}")


if __name__ == "__main__":
    main()
