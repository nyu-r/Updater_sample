import json
import subprocess
import sys
from pathlib import Path


def load_manifest(manifest_file: Path) -> dict:
    if not manifest_file.exists():
        return {}
    with manifest_file.open("r", encoding="utf-8") as f:
        return json.load(f)


def compare_versions(left: str, right: str) -> int:
    def parse(version: str) -> tuple[int, int, int]:
        return tuple(int(part) for part in version.split("."))

    return (parse(left) > parse(right)) - (parse(left) < parse(right))


def resolve_update_source(manifest_file: Path, manifest: dict) -> Path:
    source = manifest.get("update_source_file", "payload/v1_1_0/app.py")
    return (manifest_file.parent / source).resolve()


def spawn_source_replacer(source: Path, target: Path, restart_argv: list[str], delay_seconds: float = 1.5) -> None:
    helper = f"""
import os
import pathlib
import shutil
import subprocess
import sys
import time

source = pathlib.Path(r"{source}")
target = pathlib.Path(r"{target}")
restart_argv = {restart_argv!r}

time.sleep({delay_seconds})
if not source.exists():
    raise FileNotFoundError(f"更新元が見つかりません: {{source}}")

temp_target = target.with_suffix(target.suffix + ".tmp")
shutil.copy2(source, temp_target)
os.replace(temp_target, target)
subprocess.Popen(restart_argv, cwd=str(target.parent))
"""

    subprocess.Popen(
        [sys.executable, "-c", helper],
        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
    )
