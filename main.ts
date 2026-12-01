// make.fun entry (Node 22, standard library only): writes the post's address to /output/POST.json, where the gate
// reads it. The entry is the post itself — a video on this bounty's subject, ending on make.fun's referral card and
// the play code, posted natively from a public account with make.fun or @makefunai in its text — and POST.json names
// that post. Nothing this program says about the post is scored.
//
// The address the share sheet copies carries tracking parameters (`?s=20`, `?a=…`), which X's own pages drop; this
// program rebuilds the canonical address from the account and the post's id, so the gate reads the post and not a
// share link, and refuses a file that names something else.
//
// Inside the grader the two paths are /bot and /output; outside it:
//   mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const BOT_DIR = process.env.MAKEFUN_BOT_DIR ?? '/bot';
const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

const POST_ADDRESS = /^https?:\/\/(?:www\.|mobile\.)?(?:x|twitter)\.com\/([A-Za-z0-9_]{1,15})\/status(?:es)?\/(\d{1,20})(?:[/?#].*)?$/;

function readPostUrl(): string {
  const text = readFileSync(join(BOT_DIR, 'POST.json'), 'utf8');
  let parsed: unknown;
  try {
    parsed = JSON.parse(text);
  } catch (err) {
    throw new Error(`POST.json is not JSON: ${(err as Error).message}`);
  }
  const url = (parsed as { url?: unknown } | null)?.url;
  if (typeof url !== 'string' || url.trim() === '') {
    throw new Error('POST.json holds no "url" string');
  }
  const match = POST_ADDRESS.exec(url.trim());
  if (match === null) {
    throw new Error(`POST.json names no X post: ${url}`);
  }
  const [, handle, id] = match;
  return `https://x.com/${handle}/status/${id}`;
}

let url: string;
try {
  url = readPostUrl();
} catch (err) {
  console.error(`${(err as Error).message} (read from ${BOT_DIR})`);
  process.exit(1);
}

mkdirSync(OUTPUT_DIR, { recursive: true });
writeFileSync(join(OUTPUT_DIR, 'POST.json'), `${JSON.stringify({ url })}\n`);
console.log(`POST.json: ${url}`);
