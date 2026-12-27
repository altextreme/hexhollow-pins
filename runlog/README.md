# Run log

One file per Central-time day: runlog/YYYY-MM-DD.md, named for the day the run started. Each file holds that day's rows, oldest first, under the same table header as before.
Moved out of PIPELINE.md on Nov 29 2026, rows unchanged, because PIPELINE.md had grown to about 90 KB and the GitHub connector can only replace whole files, so a run could no longer append its row. Day files stay small, so a run only ever rewrites one short file.
To append: read today's file if it exists, add the new row at the end, and write it back. If it does not exist, create it with the header line, a blank line and the table header below, then the row.
To read recent rows: list this folder, sort the day files by name, and read the newest ones until you have the rows you need.

| Date | Listing | Format | Display face | Pin file | Board | Buffer post | Notes |
|---|---|---|---|---|---|---|---|

## Board test (approved Dec 27 2026: "Test the pin boards")

Question: do the same edutainment pins get shown more on the Witchy Vibes board than on the product boards? This section decides "the right board" for the daily pin run while the test is on. It changes nothing else: topics, products, link rule, design, review and scheduling stay as they are.

1. Count the run log rows whose Notes contain "board test". This pin's number N is that count plus 1. If N is over 16, the test is full: use the product board as PIPELINE.md lists it and write no tag.
2. Pick the topic, product, link or no link, and design first, then look up the board by N, so the board never steers the content:
   - N = 1, 2, 5, 6, 9, 10, 13, 14: Witchy Vibes, `1111967032937184729`
   - N = 3, 4, 7, 8, 11, 12, 15, 16: the product board, meaning apparel `1111967032937184648` for clothing, or mugs and gifts `1111967032937184649` for mugs, tumblers and totes
3. Put that id in `metadata.pinterest.boardServiceId`, the board's name in the Board column, and "board test N of 16, Witchy Vibes" or "board test N of 16, product board" in Notes, next to "link" or "no link". Because link and no link take turns, each board gets both.
4. Write the tag only on a row whose pin was queued in Buffer. A skipped or failed run gets no tag, so the next run takes the same N.

Pins already queued or posted before Dec 28 are not part of the test and are never moved.
