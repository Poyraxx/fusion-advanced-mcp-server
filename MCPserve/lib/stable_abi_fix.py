"""Provide python3.dll for Fusion's bundled Python on Windows.

Fusion ships ``python3XY.dll`` but not the ``python3.dll`` stable-ABI forwarder.
Packages that publish ``abi3`` wheels (for example ``cryptography``, a hard
dependency of ``mcp`` 2.x) link against ``python3.dll`` and fail with
"DLL load failed" without it.

This module has no Fusion dependency so it can be used both by the add-in and by
``install_mcp_for_fusion.py``.
"""

from __future__ import annotations

import io
import os
import re
import shutil
import sys
import urllib.request
import zipfile
from pathlib import Path

FORWARDER_NAME = "python3.dll"


def _runtime_dll_name(python_dir: Path) -> str | None:
    """Return e.g. 'python314' for the runtime DLL next to python.exe."""
    for dll in sorted(python_dir.glob("python3*.dll")):
        if re.fullmatch(r"python3\d+\.dll", dll.name, re.IGNORECASE):
            return dll.stem.lower()
    return None


def _forwarder_matches(dll_path: Path, runtime_name: str) -> bool:
    try:
        data = dll_path.read_bytes()
    except OSError:
        return False
    targets = {m.lower() for m in re.findall(rb"python3\d+", data, re.IGNORECASE)}
    return targets == {runtime_name.encode("ascii")}


def _local_candidates(runtime_name: str):
    minor = runtime_name[len("python3"):]
    roots = []
    local_app_data = os.environ.get("LOCALAPPDATA")
    if local_app_data:
        roots.append(Path(local_app_data) / "Programs" / "Python" / f"Python3{minor}")
    for env_name in ("ProgramFiles", "ProgramW6432"):
        base = os.environ.get(env_name)
        if base:
            roots.append(Path(base) / "Python" / f"Python3{minor}")
            roots.append(Path(base) / f"Python3{minor}")
    roots.append(Path(sys.base_prefix))
    for root in roots:
        yield root / FORWARDER_NAME


def _runtime_version(python_exe: Path) -> str | None:
    import subprocess

    try:
        out = subprocess.run(
            [str(python_exe), "-c", "import platform; print(platform.python_version())"],
            capture_output=True, text=True, timeout=60, check=True,
        ).stdout.strip()
    except Exception:
        return None
    return out if re.fullmatch(r"\d+\.\d+\.\d+", out) else None


def _download_from_python_org(version: str, runtime_name: str) -> bytes | None:
    url = f"https://www.python.org/ftp/python/{version}/python-{version}-embed-amd64.zip"
    with urllib.request.urlopen(url, timeout=120) as response:
        archive = zipfile.ZipFile(io.BytesIO(response.read()))
    data = archive.read(FORWARDER_NAME)
    targets = {m.lower() for m in re.findall(rb"python3\d+", data, re.IGNORECASE)}
    return data if targets == {runtime_name.encode("ascii")} else None


def ensure_python3_dll(python_exe, allow_download: bool = True, log=print) -> Path | None:
    """Make sure python3.dll sits next to ``python_exe``. Returns its path or None."""
    if os.name != "nt" or not python_exe:
        return None
    python_dir = Path(python_exe).parent
    target = python_dir / FORWARDER_NAME
    runtime_name = _runtime_dll_name(python_dir)
    if runtime_name is None:
        return target if target.exists() else None
    if target.exists() and _forwarder_matches(target, runtime_name):
        return target

    for candidate in _local_candidates(runtime_name):
        if candidate.exists() and _forwarder_matches(candidate, runtime_name):
            shutil.copy2(candidate, target)
            log(f"Copied {candidate} -> {target}")
            return target

    if allow_download:
        version = _runtime_version(Path(python_exe))
        if version:
            try:
                data = _download_from_python_org(version, runtime_name)
            except Exception as exc:
                log(f"Could not download python3.dll from python.org: {exc}")
                data = None
            if data:
                target.write_bytes(data)
                log(f"Installed python3.dll from python.org embeddable package {version} -> {target}")
                return target

    log(
        f"python3.dll is missing next to {python_exe}; abi3 packages such as cryptography "
        f"cannot load. Copy python3.dll from a CPython {runtime_name[6]}.{runtime_name[7:]} install."
    )
    return None


def preload_python3_dll(python_exe) -> bool:
    """Load python3.dll into the current process so abi3 extensions resolve it."""
    if os.name != "nt" or not python_exe:
        return False
    dll_path = Path(python_exe).parent / FORWARDER_NAME
    if not dll_path.exists():
        return False
    try:
        import ctypes

        os.add_dll_directory(str(dll_path.parent))
        ctypes.WinDLL(str(dll_path))
        return True
    except Exception:
        return False
