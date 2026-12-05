// Grader entry point: render the chosen front page into /output.
// The grader mounts an empty directory at /output; only the known
// output file inside it is replaced, never the directory itself.
import { execFileSync } from "node:child_process";
import { existsSync, mkdirSync, rmSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.argv[2] ?? "/output";
const outFile = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
if (existsSync(outFile)) {
  rmSync(outFile);
}
execFileSync("python3", [join(here, "render.py"), "A", outFile], {
  stdio: "inherit",
});
console.log(`rendered ${outFile}`);
