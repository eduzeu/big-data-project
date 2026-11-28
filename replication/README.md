# Static replication evidence

The official Opportunity Insights life-expectancy page links to
https://github.com/michaelstepner/healthinequality-code. We inspected commit
`ea86c0d2f8762c8738d1ee8ca506c21d5a1c4ef7` and scanned 118 Stata scripts for
2,300 static statements. Only Online Tables 11 and 15 are explicitly bound to
our collection. The other eight datasets currently have no script evidence.

```bash
git clone https://github.com/michaelstepner/healthinequality-code.git replication/local/healthinequality-code
git -C replication/local/healthinequality-code checkout ea86c0d2f8762c8738d1ee8ca506c21d5a1c4ef7
python stata_context.py --source-dir replication/local/healthinequality-code
```

Raw code and the complete extraction remain local and ignored by git. The pinned
input snapshot retains the table export sections and called county helper source
with exact line numbers, original URL and file hash. Expressions preserve macros;
the scanner does not execute Stata, reconstruct complete lineage or establish
microdata-level correctness. Downloaded `.dta` files are data, not analysis code.

The previously evaluated descriptions did not use this evidence. Its effect will
be tested only by the prepared paper-plus-script condition on the two linked
tables. Do not describe that effect as measured before those calls run.
