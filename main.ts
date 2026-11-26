// news-image-20261126 v3 — entrypoint.
// Copies the pre-rendered entry.png (drawn by render.py, Pillow, all
// artwork hand-drawn flat vector) into the grader output directory and
// verifies it: PNG magic, 1024x1024, under 1 MiB, sha256 identical to
// the source file in this repository. Node 22, stdlib only, no network.
import { createHash } from "node:crypto";
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = dirname(fileURLToPath(import.meta.url));
const SRC = join(ROOT, "entry.png");
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "out";
const DEST = join(OUT_DIR, "entry.png");

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

function sha256(buf: Buffer): string {
  return createHash("sha256").update(buf).digest("hex");
}

function verifyPngStructure(buf: Buffer): void {
  // Walk the PNG chunk chain: every chunk must be well-formed, its CRC
  // must match, and the file must end with a complete IEND chunk.
  if (buf.readUInt32BE(8) !== 13 || buf.toString("ascii", 12, 16) !== "IHDR") {
    throw new Error("entry.png has no IHDR chunk where one is expected");
  }
  if (buf[24] !== 8 || buf[25] !== 2) {
    throw new Error(
      `entry.png is bit depth ${buf[24]} / colour type ${buf[25]}, expected 8 / 2 (RGB)`,
    );
  }
  let pos = 8;
  let seenIEND = false;
  while (pos + 8 <= buf.length) {
    const len = buf.readUInt32BE(pos);
    const type = buf.toString("ascii", pos + 4, pos + 8);
    const end = pos + 12 + len;
    if (end > buf.length) {
      throw new Error(`entry.png chunk ${type} overruns the file`);
    }
    const storedCrc = buf.readUInt32BE(pos + 8 + len);
    // CRC-32 (IEEE) over chunk type + data, computed in pure JS.
    let crc = 0xffffffff;
    for (let i = pos + 4; i < pos + 8 + len; i++) {
      crc ^= buf[i];
      for (let b = 0; b < 8; b++) {
        crc = crc & 1 ? 0xedb88320 ^ (crc >>> 1) : crc >>> 1;
      }
    }
    if (((crc ^ 0xffffffff) >>> 0) !== storedCrc) {
      throw new Error(`entry.png chunk ${type} fails its CRC check`);
    }
    pos = end;
    if (type === "IEND") {
      seenIEND = true;
      break;
    }
  }
  if (!seenIEND || pos !== buf.length) {
    throw new Error("entry.png does not end with a complete IEND chunk");
  }
}

function main(): void {
  const src = readFileSync(SRC);
  if (src.length === 0 || src.length >= 1048576) {
    throw new Error(`entry.png size ${src.length} bytes is not under 1 MiB`);
  }
  if (!src.subarray(0, 8).equals(PNG_MAGIC)) {
    throw new Error("entry.png is not a PNG (bad magic bytes)");
  }
  verifyPngStructure(src);
  const width = src.readUInt32BE(16);
  const height = src.readUInt32BE(20);
  if (width !== 1024 || height !== 1024) {
    throw new Error(`entry.png is ${width}x${height}, expected 1024x1024`);
  }
  const srcHash = sha256(src);
  mkdirSync(OUT_DIR, { recursive: true });
  copyFileSync(SRC, DEST);
  const out = readFileSync(DEST);
  if (sha256(out) !== srcHash) {
    throw new Error("copied entry.png hash differs from source");
  }
  if (statSync(DEST).size !== src.length) {
    throw new Error("copied entry.png size differs from source");
  }
  console.log(`entry.png ${width}x${height} ${src.length} bytes sha256=${srcHash}`);
}

main();
