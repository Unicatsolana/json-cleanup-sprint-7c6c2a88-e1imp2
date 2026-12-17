import os

PROGRAM = """const fs = require("fs");

const records = JSON.parse(fs.readFileSync(0, "utf8"));
const firstById = new Map();

// One pass: the first record for an id wins; later duplicates are dropped.
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Compare ids directly so large safe integers order exactly, never as strings.
const cleaned = [...firstById.values()].sort(
  (a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0)
);
process.stdout.write(JSON.stringify(cleaned));
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(PROGRAM)
