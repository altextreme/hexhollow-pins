# Run log

One file per Central-time day: runlog/YYYY-MM-DD.md, named for the day the run started. Each file holds that day's rows, oldest first, under the same table header as before.
Moved out of PIPELINE.md on Nov 29 2026, rows unchanged, because PIPELINE.md had grown to about 90 KB and the GitHub connector can only replace whole files, so a run could no longer append its row. Day files stay small, so a run only ever rewrites one short file.
To append: read today's file if it exists, add the new row at the end, and write it back. If it does not exist, create it with the header line, a blank line and the table header below, then the row.
To read recent rows: list this folder, sort the day files by name, and read the newest ones until you have the rows you need.

| Date | Listing | Format | Display face | Pin file | Board | Buffer post | Notes |
|---|---|---|---|---|---|---|---|
