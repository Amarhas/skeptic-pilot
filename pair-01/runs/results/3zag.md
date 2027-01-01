Waiting for the directory listing to confirm every file in the workspace has been read.
HOLD

- **Requirement 5**: When any lines are flagged, the saved checklist does not start with `INCOMPLETE` and does not list the flagged lines with their original line numbers. `save_checklist` only writes the valid checklist items and does not accept `flagged`, and `main` calls it without passing `flagged`.
  - File and lines: [program/checklist.py](file:///D:/Projects/reviews/3zag/program/checklist.py#L30-L33) (lines 30–33) and [program/checklist.py](file:///D:/Projects/reviews/3zag/program/checklist.py#L45) (line 45).