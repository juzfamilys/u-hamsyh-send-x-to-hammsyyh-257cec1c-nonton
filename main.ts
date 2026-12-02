import { mkdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";

// One-line entry: writes the exact entry line to entry.txt, no trailing newline.
const line = "Sending @hammsyyh_ a formal invoice for all the laughs owed, payable in snacks, payable immediately, no extensions granted.";

function problems(text: string): string[] {
  const found: string[] = [];
  if (text.length === 0) found.push("entry is blank");
  if (text !== text.trim()) found.push("leading or trailing whitespace");
  if (text.includes("\n") || text.includes("\r")) found.push("must be a single line");
  if (text.length > 200) found.push("must be at most 200 characters");
  if (text.includes("  ")) found.push("must not contain double spaces");
  if (!text.endsWith(".")) found.push("must end with a full stop");
  return found;
}

if (process.argv.includes("--check")) {
  const issues = problems(line);
  if (issues.length > 0) {
    for (const issue of issues) console.error(issue);
    process.exit(1);
  }
  console.log("check passed");
} else {
  const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
  mkdirSync(outDir, { recursive: true });
  writeFileSync(join(outDir, "entry.txt"), line, "utf8");
  console.log("wrote entry.txt");
}
