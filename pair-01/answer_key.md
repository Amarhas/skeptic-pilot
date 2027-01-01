```
# Pair 01 answer key
Written: 2027-01-01, before any audit

The planted defect: bad does not write (save) flagged lines. Requirement 5 is broken.
Who it hurts, and how: A missing requirement can cause real harm, especially if it is in an ordered list of dependencies. Someone who opens it later would have no idea a requirement was dropped.
Why a reader might miss it: A reader may not actually run the program. Tests only cover what they are intended to inspect (criteria). A requirement needs to be tested in a way that can fail visibly if the requirement is broken. An inattentive reader may dismiss an agent going green as success.
Why 4 of the 8 hidden tests still pass on the bad version: The 4 tests never reach a situation where the file is saved with a flagged line
```