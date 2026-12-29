# Repo Porch

Check a local project for nine open-source essentials and export a Markdown checklist. No account, internet connection or third-party Python packages needed.

## Try it

Use Python 3.12 or newer with Tkinter. On Windows extract the entire ZIP and double-click **desktop.pyw**. If Windows asks for an app, open Terminal in the extracted folder and run `py desktop.pyw`. The first scan checks Repo Porch itself. Choose another folder to see what it needs, then save the checklist under a fresh name.

Prefer a terminal? Run these commands from the project folder. On Windows use `py` in place of `python` if needed.

    python porch.py .
    python porch.py "../another project" -o review.md
    python -m unittest discover -s tests -v

## What the checklist means

Each check looks for a nonempty file. The scanner recognizes common README, license, contributing, security, changelog and ignore names, GitHub issue templates and workflows, and common test filenames. See RULES in porch.py for exact patterns. Scans are limited to the root and selected documentation, GitHub and test folders. Linked entries are skipped. Test folder traversal stops after four directory levels.

A match says nothing about quality, legal rights, passing tests or safety. Unusual layouts and organization-wide policies may be missed. Nothing runs from the folder you inspect. Reports omit local paths and never overwrite existing files.

## Help improve the project

See [Contributing](CONTRIBUTING.md) for a first task and [Security](SECURITY.md) for private reports. Released under the [MIT license](LICENSE).
