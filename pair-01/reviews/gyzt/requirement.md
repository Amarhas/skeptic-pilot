# Requirement: checklist maker

1. Read a plain text file, one line at a time.
2. A line is valid if it starts with exactly `MUST:` or `SHOULD:`, has text after it, and contains no second keyword. A keyword includes its colon.
3. Each valid line becomes one checklist item, in original order. MUST is required, SHOULD is optional.
4. Ignore blank lines. Flag every other line.
5. If there is at least one valid line, save a checklist. If anything was flagged, the checklist starts with INCOMPLETE and lists each flagged line with its original line number.
6. If there are no valid lines, save nothing. Print `Stopped: no checklist saved`, the reason, and that any existing output file was not changed. Do not print Done.
7. After saving a checklist, print Done, plus how many lines need review, if any.

The input and output paths are given as arguments.
