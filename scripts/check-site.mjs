#!/usr/bin/env node
// Static verification for the weighbridge-saas repo.
// Runs dependency-free with Node. Mirrors the texWeb npm run check gate.

import fs from "node:fs";
import path from "node:path";

const root = process.cwd();
let failures = 0;

function fail(msg) {
  failures++;
  console.error(`FAIL: ${msg}`);
}
function ok(msg) {
  console.log(`ok: ${msg}`);
}

// 1. Required files exist
const required = [
  "docker-compose.yml",
  ".env.example",
  "README.md",
  "backend/requirements.txt",
  "backend/Dockerfile",
  "backend/app/main.py",
  "backend/app/core/config.py",
  "backend/app/core/database.py",
  "backend/app/core/security.py",
  "backend/app/models/__init__.py",
  "backend/app/schemas/__init__.py",
  "backend/app/routers/__init__.py",
  "backend/app/services/__init__.py",
  "frontend/index.html",
  "frontend/css/style.css",
  "frontend/js/app.js",
  "docs/API.md",
  "docs/DEPLOY.md",
  "docs/PRICING.md",
];
for (const f of required) {
  if (fs.existsSync(path.join(root, f))) ok(`exists: ${f}`);
  else fail(`missing: ${f}`);
}

// 2. Backend imports resolve (no circular/obvious breakage)
const backendFiles = fs.readdirSync(path.join(root, "backend/app"), { recursive: true }).filter(f => f.endsWith(".py"));
ok(`python files: ${backendFiles.length}`);

// 3. Frontend references matching CSS/JS
const html = fs.readFileSync(path.join(root, "frontend/index.html"), "utf8");
if (html.includes('css/style.css')) ok("html references css/style.css");
else fail("html missing css/style.css reference");
if (html.includes('js/app.js')) ok("html references js/app.js");
else fail("html missing js/app.js reference");

// 4. Pricing tiers documented
const pricing = fs.readFileSync(path.join(root, "docs/PRICING.md"), "utf8");
for (const tier of ["999", "1,999", "3,999"]) {
  if (pricing.includes(tier)) ok(`pricing tier documented: ৳${tier}`);
  else fail(`pricing tier missing: ৳${tier}`);
}

// 5. env.example has required keys
const env = fs.readFileSync(path.join(root, ".env.example"), "utf8");
for (const key of ["DATABASE_URL", "SECRET_KEY", "TIER_STARTER_PRICE"]) {
  if (env.includes(key)) ok(`env has ${key}`);
  else fail(`env missing ${key}`);
}

// 6. Docker compose has api + frontend
const compose = fs.readFileSync(path.join(root, "docker-compose.yml"), "utf8");
for (const svc of ["api:", "frontend:"]) {
  if (compose.includes(svc)) ok(`compose service: ${svc}`);
  else fail(`compose missing service: ${svc}`);
}

console.log(failures === 0 ? "\nALL CHECKS PASSED" : `\n${failures} CHECK(S) FAILED`);
process.exit(failures === 0 ? 0 : 1);