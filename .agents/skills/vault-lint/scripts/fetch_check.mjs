#!/usr/bin/env node
// 擷取完整性自檢：把網頁用 defuddle 轉成 markdown，再拿原始 HTML 的標題與長段落
// 逐一比對輸出，找出被 defuddle 當雜訊刪掉的內容；有缺時用放寬選項重抓一次，
// 回報哪些補得回來。raw 是 write-once，所以這一步要在落地 raw/fetched/ 之前跑。
//
// 用法：
//   node fetch_check.mjs <URL 或 HTML 檔> [--url <原始網址>] [--out <檔.md>] [--relaxed]
//
//   --url      來源是本機 HTML 檔時給原始網址，相對連結才會解析成正確的絕對網址
//   --out      把 markdown 寫到檔案（預設不寫，只印報告）
//   --relaxed  寫出放寬過濾的版本（預設寫 defuddle 預設輸出）
//
// 輸出（machine-readable，一行一筆）：
//   MISSING:<heading|paragraph>:<原因>:<文字開頭>   預設輸出缺的內容
//   RECOVERED:<heading|paragraph>:<文字開頭>        放寬後補回
//   STILL-MISSING:<heading|paragraph>:<文字開頭>    放寬後仍缺（多半是頁面元件，需人判讀）
//   SUMMARY:headings=<缺>/<總> paragraphs=<缺>/<總> recovered=<n> still=<n>
//   CHECK:complete
//
// 結束碼：0 跑完（有無缺漏看報告）；2 參數或讀取錯誤；3 找不到 defuddle。
//
// 限制：只對伺服器端就送出完整 HTML 的頁面有效；內容靠 JavaScript 載入的頁面，
// 原始 HTML 沒有那些標題，比對查不出來。defuddle 找不到時設環境變數
// DEFUDDLE_DIR 指向套件目錄（內含 dist/node.js）。

import { readFileSync, writeFileSync, existsSync, realpathSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { createRequire } from 'node:module';
import { pathToFileURL } from 'node:url';
import path from 'node:path';

const RELAXED = {
  removePartialSelectors: false,
  removeLowScoring: false,
  removeContentPatterns: false,
};
const LONG_PARAGRAPH = 120;
const PREFIX = 60;

function fail(code, message) {
  process.stderr.write(`${message}\n`);
  process.exit(code);
}

function tryExec(cmd, args) {
  try {
    return execFileSync(cmd, args, { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }).trim();
  } catch {
    return '';
  }
}

function packageDirFromBin(bin) {
  if (!bin || !existsSync(bin)) return '';
  const real = realpathSync(bin);
  // 兩種常見佈局：執行檔是指向 dist/cli.js 的連結（往上兩層是套件目錄），
  // 或是 node_modules/.bin 裡的包裝檔（套件在隔壁的 node_modules/defuddle）。
  const guesses = [
    path.dirname(path.dirname(real)),
    path.join(path.dirname(path.dirname(real)), 'defuddle'),
  ];
  for (const guess of guesses) {
    if (existsSync(path.join(guess, 'dist', 'node.js'))) return realpathSync(guess);
  }
  return '';
}

function locateDefuddle() {
  const candidates = [];
  if (process.env.DEFUDDLE_DIR) candidates.push(process.env.DEFUDDLE_DIR);
  candidates.push(packageDirFromBin(tryExec('mise', ['which', 'defuddle'])));
  for (const dir of (process.env.PATH || '').split(path.delimiter)) {
    if (dir) candidates.push(packageDirFromBin(path.join(dir, 'defuddle')));
  }
  const globalRoot = tryExec('npm', ['root', '-g']);
  if (globalRoot) candidates.push(path.join(globalRoot, 'defuddle'));
  return candidates.find((dir) => dir && existsSync(path.join(dir, 'dist', 'node.js'))) || '';
}

const normalize = (text) => text.toLowerCase().replace(/[^\p{L}\p{N}]+/gu, '');
const clean = (text) => text.replace(/\s+/g, ' ').trim();

function collect(document) {
  for (const node of document.querySelectorAll('script, style, svg, noscript, template')) {
    node.remove();
  }
  const headings = [...document.querySelectorAll('h1, h2, h3, h4')]
    .map((node) => clean(node.textContent || ''))
    .filter(Boolean);
  const paragraphs = [...document.querySelectorAll('p')]
    .map((node) => clean(node.textContent || ''))
    .filter((text) => text.length > LONG_PARAGRAPH);
  return { headings, paragraphs };
}

function missingFrom(markdown, items, prefixOnly) {
  // 連結網址會插在文字中間，先拿掉再比對。
  const haystack = normalize(markdown.replace(/\]\([^)]*\)/g, ']'));
  return items.filter((text) => {
    const needle = normalize(prefixOnly ? text.slice(0, PREFIX) : text);
    return needle && !haystack.includes(needle);
  });
}

function reasonFor(text, removals) {
  const needle = normalize(text.slice(0, 40));
  const hit = removals.find((item) => normalize(String(item.text || '')).includes(needle));
  return hit ? `${hit.step}(${hit.reason})` : 'unknown';
}

const args = process.argv.slice(2);
const valueOf = (flag) => (args.includes(flag) ? args[args.indexOf(flag) + 1] || '' : '');
const outFile = valueOf('--out');
const baseUrl = valueOf('--url');
const writeRelaxed = args.includes('--relaxed');
const positional = args.filter(
  (arg, index) => !arg.startsWith('--') && !['--out', '--url'].includes(args[index - 1]),
);
const source = positional[0];
if (!source || (args.includes('--out') && !outFile) || (args.includes('--url') && !baseUrl)) {
  fail(2, '用法：node fetch_check.mjs <URL 或 HTML 檔> [--url <原始網址>] [--out <檔.md>] [--relaxed]');
}

const packageDir = locateDefuddle();
if (!packageDir) {
  fail(3, '找不到 defuddle；請先安裝（npm install -g defuddle），或設 DEFUDDLE_DIR 指向套件目錄');
}
const nodeEntry = path.join(packageDir, 'dist', 'node.js');
const { Defuddle } = await import(pathToFileURL(nodeEntry).href);
const linkedomEntry = createRequire(nodeEntry).resolve('linkedom');
const linkedom = await import(pathToFileURL(linkedomEntry).href);
const parseHTML = linkedom.parseHTML || linkedom.default.parseHTML;

const isUrl = /^https?:\/\//i.test(source);
let html;
try {
  if (isUrl) {
    const response = await fetch(source, { headers: { 'user-agent': 'Mozilla/5.0' } });
    if (!response.ok) fail(2, `抓取失敗：HTTP ${response.status}`);
    html = await response.text();
  } else {
    html = readFileSync(source, 'utf8');
  }
} catch (error) {
  fail(2, `讀取失敗：${error.message}`);
}

async function extract(options) {
  // defuddle 的 debug 模式會往 console.log 印大量過程，這裡只要回傳值。
  const original = console.log;
  console.log = () => {};
  try {
    return await Defuddle(parseHTML(html).document, isUrl ? source : baseUrl || 'https://example.invalid/', {
      markdown: true,
      debug: true,
      ...options,
    });
  } finally {
    console.log = original;
  }
}

const { headings, paragraphs } = collect(parseHTML(html).document);
const base = await extract({});
const removals = base.debug?.removals || [];
const missing = [
  ...missingFrom(base.content, headings, false).map((text) => ({ kind: 'heading', text })),
  ...missingFrom(base.content, paragraphs, true).map((text) => ({ kind: 'paragraph', text })),
];

let relaxed = null;
let recovered = [];
let still = missing;
if (missing.length) {
  relaxed = await extract(RELAXED);
  const lost = (item) =>
    missingFrom(relaxed.content, [item.text], item.kind === 'paragraph').length > 0;
  recovered = missing.filter((item) => !lost(item));
  still = missing.filter(lost);
}

const head = (text) => text.slice(0, 80);
for (const item of missing) {
  console.log(`MISSING:${item.kind}:${reasonFor(item.text, removals)}:${head(item.text)}`);
}
for (const item of recovered) console.log(`RECOVERED:${item.kind}:${head(item.text)}`);
for (const item of still) console.log(`STILL-MISSING:${item.kind}:${head(item.text)}`);
const count = (kind) => missing.filter((item) => item.kind === kind).length;
console.log(
  `SUMMARY:headings=${count('heading')}/${headings.length} ` +
    `paragraphs=${count('paragraph')}/${paragraphs.length} ` +
    `recovered=${recovered.length} still=${still.length}`,
);

if (outFile) {
  const chosen = writeRelaxed ? relaxed || (await extract(RELAXED)) : base;
  writeFileSync(outFile, chosen.content);
}
console.log('CHECK:complete');
