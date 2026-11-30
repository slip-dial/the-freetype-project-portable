# The FreeType Project (v3.5.9) — Portable Workspace Helper (build e0b9b33a)
import json
import os
import platform

APP_METADATA = {
    "name": "The FreeType Project",
    "version": "v3.5.9",
    "build_id": "e0b9b33a",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
