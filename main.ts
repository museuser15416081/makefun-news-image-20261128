/**
 * The page itself is drawn by make_newspaper.py. This ships the committed PNG so the
 * platform's copy is byte-for-byte the same on every run.
 */
const fs = require("node:fs");
const path = require("node:path");

const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
fs.mkdirSync(outDir, { recursive: true });
fs.copyFileSync(path.join(__dirname, "entry.png"), path.join(outDir, "entry.png"));
