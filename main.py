import os

ENTRY = """const fs = require("node:fs");

// Read all of stdin at once; the input is one valid JSON array.
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: index by id, keeping only the first record for each id.
// Later duplicates are dropped whole, and kept records are untouched,
// so every field (nested ones included) survives exactly as parsed.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Relational comparison sorts numerically for negatives and for large
// safe integers alike, with no subtraction that could overflow.
const sortedRecords = Array.from(firstById.values()).sort(
  (a, b) => (a.id > b.id) - (a.id < b.id)
);

process.stdout.write(JSON.stringify(sortedRecords));
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
