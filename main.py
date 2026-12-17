import os

ENTRY = """const fs = require("node:fs");
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass, first record per id wins; later duplicates are dropped.
const seenIds = new Set();
const kept = [];
for (const record of records) {
  if (!seenIds.has(record.id)) {
    seenIds.add(record.id);
    kept.push(record);
  }
}

// Ids are unique now, so this two-way compare is exact numeric
// order, negatives and large safe integers included.
kept.sort((a, b) => (a.id < b.id ? -1 : 1));
process.stdout.write(JSON.stringify(kept));
"""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
