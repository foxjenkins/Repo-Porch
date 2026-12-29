# Contributing

An easy first contribution is adding a test filename pattern for another programming language.

1. Open an issue with a small example folder layout. Leave private data out.
2. Fork the repository and work on a branch.
3. Add a test in tests/test_porch.py covering a match and a near miss.
4. Run `python -m unittest discover -s tests -v` and check the desktop view if you changed it.
5. Open a pull request explaining the behavior change and test results.

Keep scans local, bounded and read-only. Avoid extra dependencies.
