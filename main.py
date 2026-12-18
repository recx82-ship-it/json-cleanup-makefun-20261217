"""Write the entry text: a Node.js 22 JSON-cleanup program.

The program reads a JSON array of records from stdin, keeps the first
record for each id (later duplicates, whatever they carry, are dropped),
sorts the survivors by ascending numeric id, and writes the JSON array
to stdout with every field preserved.
"""

import os

PROGRAM = """\
import { readFileSync } from "node:fs";

// Read the whole input: one JSON array of records, always valid
// (the replace strips a byte-order mark JSON.parse would reject).
const records = JSON.parse(readFileSync(0, "utf8").replace(/^\\uFEFF/, ""));

// One pass, indexing by id: only the first record per id is stored,
// with all its fields; every later duplicate is dropped.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Sort by ascending numeric id. Comparing with > and < rather than
// subtracting stays exact at the safe-integer extremes, and
// negatives sort numerically, not as strings.
const sorted = [...firstById.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id),
);

// Exactly the resulting array on stdout, nothing else. An empty input
// array flows through every step and prints as [].
process.stdout.write(JSON.stringify(sorted));
"""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(PROGRAM)


if __name__ == "__main__":
    main()
