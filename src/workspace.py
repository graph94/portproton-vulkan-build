# PortProton (v3.0.3) — Portable Workspace Helper (build 6bdc1d51)
import json
import os
import platform

APP_METADATA = {
    "name": "PortProton",
    "version": "v3.0.3",
    "build_id": "6bdc1d51",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
