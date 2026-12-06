// Grader entry point: ship the committed front page into /output.
// The grader image is plain Node (no python3/PIL), so this script only
// validates the committed PNG and copies it. The output directory
// itself is never removed; only the known output file is replaced.
import { chmodSync, copyFileSync, existsSync, mkdirSync, readFileSync, rmSync, statSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const srcFile: string = fileURLToPath(new URL("./entry.png", import.meta.url));
const outDir: string = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const outFile: string = join(outDir, "entry.png");

const MAX_BYTES: number = 1024 * 1024;
const MAX_DIM: number = 1024;

function fail(message: string): never {
  console.error(`main.ts: ${message}`);
  process.exit(1);
}

if (!existsSync(srcFile)) {
  fail("committed entry.png is missing next to main.ts");
}

const size: number = statSync(srcFile).size;
if (size <= 0 || size > MAX_BYTES) {
  fail(`entry.png size ${size} is outside 1..${MAX_BYTES} bytes`);
}

const head: Buffer = readFileSync(srcFile).subarray(0, 24);
const PNG_SIG: number[] = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
for (let i = 0; i < PNG_SIG.length; i++) {
  if (head[i] !== PNG_SIG[i]) {
    fail("entry.png does not start with the PNG signature");
  }
}
const ihdrType: string = head.subarray(12, 16).toString("ascii");
if (ihdrType !== "IHDR") {
  fail("entry.png first chunk is not IHDR");
}
const width: number = head.readUInt32BE(16);
const height: number = head.readUInt32BE(20);
if (width <= 0 || height <= 0 || width > MAX_DIM || height > MAX_DIM) {
  fail(`entry.png dimensions ${width}x${height} exceed ${MAX_DIM}x${MAX_DIM}`);
}

mkdirSync(outDir, { recursive: true });
if (existsSync(outFile)) {
  rmSync(outFile);
}
copyFileSync(srcFile, outFile);
// copyFileSync carries the source mode; the grader reads /output as a
// different user, so leave the file plainly readable (0644).
chmodSync(outFile, 0o644);
console.log(`copied entry.png (${width}x${height}, ${size} bytes) to ${outFile}`);
