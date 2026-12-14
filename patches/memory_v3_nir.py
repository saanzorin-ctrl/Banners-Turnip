from pathlib import Path
import subprocess

patch = Path(__file__).resolve().with_suffix(".patch")

subprocess.run(
    ["git", "apply", "--check", str(patch)],
    check=True
)

subprocess.run(
    ["git", "apply", str(patch)],
    check=True
)

print("Memory V3 NIR patch applied")
