# Notes

Scoring extracted from RULES.txt: blind pairwise judged-code contest. A sealed gate requires `/output/entry.txt` to be UTF-8, 1–1000 characters; the judge weighs the written program text alone, two at a time, no ties.

Three biggest score determinants, in the judge brief's order:
1. On-task program — Node.js 22, reads a JSON array from stdin, writes the cleaned JSON array to stdout; any other text loses.
2. Correctness on every case — first record per id survives with all fields, later duplicates dropped, negative and large safe-integer ids sort numerically, empty array returns empty array.
3. Efficiency, then clarity and output discipline — one pass indexing by id, nothing quadratic, readable names, standard library only, no stdout noise.

Blind board: no live rank or score exists before rounds publish, so this entry is unproven on the board; local validity is not a score.

Dimension attacked: correctness with efficiency — a single-pass `Map` keeps first-wins per id in O(n), and ids are compared directly (`<`/`>`) so large safe integers order exactly instead of through subtraction or string order.
