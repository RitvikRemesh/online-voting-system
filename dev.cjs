const { existsSync } = require("node:fs");
const { join } = require("node:path");
const { spawnSync } = require("node:child_process");

const python = join(__dirname, ".venv",
  process.platform === "win32" ? "Scripts/python.exe" : "bin/python");

if (!existsSync(python)) {
  console.error("Missing .venv. Follow the Python setup in README.md before running npm run dev.");
  process.exit(1);
}

const result = spawnSync(python, ["manage.py", "runserver", ...process.argv.slice(2)], {
  cwd: __dirname,
  env: { ...process.env, DJANGO_DEBUG: "1" },
  stdio: "inherit",
});
if (result.error) console.error(result.error.message);
process.exitCode = result.status ?? 1;
