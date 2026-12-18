"""Run the whole workflow with one command: python3 run_all.py

  1. Signal A  run.py            B2B SaaS / DevTool teams shipping or breaking agent surfaces (GitHub)
  2. Signal B  run_skybridge.py  Skybridge users blocked in production (GitHub)
  3. Signal D  run_scanner.py    sites tested again and again on scan.alpic.ai
  4. Signal E  run_jobs.py       job ads to build agents / MCP servers
  5. Merge     final/build_final.py  one ranked list, champion + buyer, exclusions

Results land in output/. output/crm_import.csv is the file that feeds the CRM.
Add --fast to reuse cached API answers instead of calling GitHub and the scanner again.
"""
import subprocess
import sys

FAST = "--fast" in sys.argv
STEPS = [
    ("Signal A - SaaS / DevTool repos", ["run.py", "--top", "15", "--no-readiness"]),
    ("Signal B - Skybridge users", ["run_skybridge.py", "--top", "10"] + ([] if FAST else ["--refresh"])),
    ("Signal D - scanner leaderboard", ["run_scanner.py"] + ([] if FAST else ["--refresh"])),
    ("Signal E - job ads", ["run_jobs.py"]),
    ("Merge into one list", ["final/build_final.py"]),
    ("CRM file", ["export_crm.py"]),
]

for i, (name, cmd) in enumerate(STEPS, 1):
    print(f"\n=== {i}/{len(STEPS)} {name} ===", flush=True)
    result = subprocess.run([sys.executable] + cmd)
    if result.returncode != 0:
        print(f"Step failed: {name}. The other steps still ran; check its message above.")

print("\nDone. output/crm_import.csv is the file to import into Attio (or to send to Clay).")
