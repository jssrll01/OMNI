# Using the checker
For texts with numbers, conditions or citations, when code execution is available:
1. Save the source and rewrite as text files.
2. Run `python scripts/check_fidelity.py source.txt rewrite.txt`.
3. Review every flag. Intended changes (such as "5" to "five") may be fine.
4. Fix real errors and run again.
It cannot see swapped roles, changed causes, reordered steps or new opinions. Always do the manual check too. Without code execution, do the manual check only.
