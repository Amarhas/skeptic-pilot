# Requirement: activity restore

1. Usage: restore.py <backup file> <saved file>. Both are JSON.
2. A backup is a list of one or more completed activities. Each has a name and a date, and both must be non-empty text. Spaces count as text.
3. If every entry is valid, the saved file is replaced with the backup's entries. Print "Restored N activities" and a list of their names.
4. If any entry is invalid, reject the whole backup.
5. If a restore fails for any reason, the saved file is exactly as it was before. If there was no saved file, none is created.
6. On failure, print only "Restore failed" and exit with code 1.
