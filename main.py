import os

ENTRY = """const fs = require("node:fs");

// Read all of stdin (fd 0) and parse the JSON array.
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass by id: the first record for each id wins.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Ascending numeric id; explicit comparison is exact even for
// negative and large safe-integer ids.
const sorted = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

process.stdout.write(JSON.stringify(sorted));
"""


def main():
    target = os.environ.get("ENTRY_OUT") or "/output/entry.txt"
    if os.path.isdir(target):
        target = os.path.join(target, "entry.txt")
    try:
        os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        fallback = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
        with open(fallback, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()
