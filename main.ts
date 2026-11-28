// News-image entry (Node 22, standard library only).
// Copies the pre-rendered entry.png — drawn by draw.py in this repository —
// into the grader's output directory. A plain file copy, so both runs write
// byte-identical output. No network, no clock, no randomness.
//
// Local run: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const out = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(out, { recursive: true });
const here = fileURLToPath(new URL('.', import.meta.url));
copyFileSync(join(here, 'entry.png'), join(out, 'entry.png'));
