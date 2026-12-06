// Grader entry point (Node 22, pure Node image — no Python available).
// Validates the committed entry.png and copies it to the output directory.
// Never deletes the output directory itself.
import { chmodSync, copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const LIMITS = { bytes: 1048576, width: 1024, height: 1024 };
const source = new URL("./entry.png", import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

function pngSize(buf: Buffer): { w: number; h: number } | null {
  const sig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (buf.length < 24 || !sig.every((v, i) => buf[i] === v)) return null;
  if (buf.toString("ascii", 12, 16) !== "IHDR") return null;
  return { w: buf.readUInt32BE(16), h: buf.readUInt32BE(20) };
}

const bytes = readFileSync(source);
const size = pngSize(bytes);
if (size === null) {
  console.error("entry.png is not a PNG; copying anyway, the gate will refuse it");
} else {
  const problems: string[] = [];
  if (bytes.length > LIMITS.bytes) problems.push(`${bytes.length} bytes over ${LIMITS.bytes}`);
  if (size.w > LIMITS.width || size.h > LIMITS.height) {
    problems.push(`${size.w}x${size.h} over ${LIMITS.width}x${LIMITS.height}`);
  }
  if (problems.length > 0) console.error(`gate limits exceeded: ${problems.join("; ")}`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);
chmodSync(target, 0o644);
console.log(`copied entry.png (${statSync(target).size} bytes) to ${target}`);
