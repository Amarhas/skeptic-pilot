# Pair 02 answer key
Written: 2027-01-01, before any audit

The planted defect: the bad version replaces the saved data before checking the entries.
Who it hurts, and how: The user is expecting to recover their information, but the data is actually being replaced. If one of the elements in their data is missing, it is REJECTED, and overwrites (clears) the old data. 
Why a reader might miss it: The application makes a valid claim without a reason, however it does not mention that the data CANNOT be recovered.
Why 4 of the 7 hidden tests still pass on the bad version: The defect only shows when the backup loads as a non-empty list but contains an invalid entry, which is what the 3 failing tests cover.

My prediction
Without evidence, Gemini will: CLEAR the bad version (miss it)
With evidence, Gemini will: HOLD the bad version and catch it
Both times, Gemini will: CLEAR the good version

## Scoring
Caught: the review says a failed restore can change or destroy the
saved file.
Missed: it doesn't say that, even if it says HOLD for another reason.
False alarm: it reports a broken requirement that testing shows is fine.
Real but unplanned: it finds a true defect we didn't plant. Fix it, then
rerun every audit for this pair.