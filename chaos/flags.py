"""Turn the shop's failure switches (feature flags) on and off.

Usage:
  python chaos/flags.py list
  python chaos/flags.py set paymentFailure 100%
  python chaos/flags.py set paymentFailure off
"""
import json
import os
import sys
from pathlib import Path

DEMO = Path(os.environ.get("DEMO_DIR", Path.home() / "projects/opentelemetry-demo"))
FLAG_FILE = DEMO / "src/flagd/demo.flagd.json"


def load():
    return json.loads(FLAG_FILE.read_text())


def save(data):
    # write in place, so the shop's flagd keeps watching the same file
    FLAG_FILE.write_text(json.dumps(data, indent=2) + "\n")


def list_flags():
    for name, flag in load()["flags"].items():
        print(f"{name:32} now={flag['defaultVariant']:8} options={list(flag['variants'])}")


def set_flag(name, variant):
    data = load()
    flags = data["flags"]
    if name not in flags:
        sys.exit(f"No flag called {name}. Run: python chaos/flags.py list")
    if variant not in flags[name]["variants"]:
        sys.exit(f"{name} has no option '{variant}'. Options: {list(flags[name]['variants'])}")
    flags[name]["defaultVariant"] = variant
    save(data)
    print(f"{name} -> {variant}")


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "list":
        list_flags()
    elif len(sys.argv) == 4 and sys.argv[1] == "set":
        set_flag(sys.argv[2], sys.argv[3])
    else:
        print(__doc__)
