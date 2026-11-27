// The World in One Day - 27 November 2026 (Node 22, standard library only).
// The entry image is the entry.png beside this file, drawn by draw_image.py
// (a Pillow front page: masthead, lead story, six more stories, footer).
// This program copies it to /output/entry.png, refusing loudly if the file
// is not a whole PNG inside the competition's caps.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const here = new URL('.', import.meta.url).pathname;
const src = join(here, 'entry.png');
const out = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

const bytes = readFileSync(src);
if (bytes.length > 1048576) {
  throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB cap`);
}
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!bytes.subarray(0, 8).equals(PNG_MAGIC)) {
  throw new Error('entry.png is not a PNG');
}
// The IHDR chunk follows the 8-byte signature: 4-byte length, "IHDR",
// then width and height as big-endian uint32s.
if (bytes.length < 33 || bytes.toString('latin1', 12, 16) !== 'IHDR') {
  throw new Error('entry.png has no IHDR chunk');
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 cap`);
}

mkdirSync(out, { recursive: true });
copyFileSync(src, join(out, 'entry.png'));
const written = statSync(join(out, 'entry.png')).size;
console.log(`wrote /output/entry.png (${written} bytes)`);
