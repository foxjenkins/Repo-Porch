"""Repo Porch, a local checklist for maintainers."""
import argparse
from pathlib import Path
import re

# Each rule is a label, an accepted relative path pattern, and a next step.
RULES = [
    ("Introduction", r"(?:docs/|\.github/)?readme(?:\.(?:md|rst|txt|adoc))?", "Explain what the tool does and show a working example."),
    ("License", r"(?:licen[sc]e|copying)(?:[.-][^/]+)?", "Check reuse permissions and include applicable license terms."),
    ("Contribution guide", r"(?:docs/|\.github/)?contributing(?:\.\w+)?", "Explain how to test changes and submit a pull request."),
    ("Security policy", r"(?:docs/|\.github/)?security(?:\.\w+)?", "Provide a private reporting route for security issues."),
    ("Release notes", r"(?:docs/)?(?:changelog|history|news)(?:\.\w+)?", "List changes by version and mention migration steps."),
    ("Ignore rules", r"\.gitignore", "Exclude local settings, build output and secrets."),
    ("Issue forms", r"\.github/issue_template(?:\.md|/(?!config\.ya?ml$)[^/]+\.(?:md|ya?ml))", "Ask for reproduction steps and expected behavior."),
    ("Automation", r"\.github/workflows/[^/]+\.ya?ml", "Add a workflow to run checks on pull requests."),
    ("Tests", r"(?:(?:tests?|spec)/.*\.(?:py|js|ts|tsx|go|rs|rb|java|cs)|test_[^/]+\.py|[^/]+(?:_test\.go|\.(?:test|spec)\.[jt]sx?))", "Include a repeatable test for a core feature."),
]

def scan(folder):
    root = Path(folder)
    if not root.is_dir():
        raise NotADirectoryError("Select an existing project folder.")
    files = []
    def visit(directory, depth):
        for item in directory.iterdir():
            if item.is_symlink() or getattr(item, "is_junction", lambda: False)():
                continue
            name = item.relative_to(root).as_posix().lower()
            if item.is_file() and item.stat().st_size:
                files.append(name)
            elif item.is_dir() and (name in {"docs", ".github", ".github/issue_template",
                                              ".github/workflows", "test", "tests", "spec"}
                                     or (name.startswith(("test/", "tests/", "spec/")) and depth < 4)):
                visit(item, depth + 1)
    visit(root, 0)
    return [(title, any(re.fullmatch(pattern, f) for f in files), tip)
            for title, pattern, tip in RULES]

def report(rows):
    lines = ["# Repo Porch", "", f"Found {sum(r[1] for r in rows)} of {len(rows)} project signals.", "",
             "Checks filenames and nonzero size only. Review contents and permissions separately.", ""]
    for title, found, tip in rows:
        lines.append(f"- [{'x' if found else ' '}] {title}" + ("" if found else f". {tip}"))
    return "\n".join(lines) + "\n"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", nargs="?", default=".")
    parser.add_argument("-o", "--output", help="Create a new Markdown file")
    args = parser.parse_args()
    try:
        result = report(scan(args.folder))
        if args.output:
            with open(args.output, "x", encoding="utf-8") as output:
                output.write(result)
        else:
            print(result, end="")
    except OSError as error:
        parser.error(str(error))

if __name__ == "__main__":
    main()
