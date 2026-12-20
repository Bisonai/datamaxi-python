#!/usr/bin/env python3
"""Version-vs-tag guard for the version-driven release.

The version file is the single source of truth: merging a bump to main
releases it, and the release workflow creates the v<version> tag. This script
keeps versions and tags from drifting apart or going backwards.

  check_version.py release VERSION
      On main. Prints release=true|false to $GITHUB_OUTPUT.
      - tag vVERSION exists       -> release=false (already released)
      - VERSION < latest tag      -> error (rollback)
      - otherwise                 -> release=true
  check_version.py pr VERSION BASE_VERSION
      On a PR. Errors if VERSION < latest tag, or if the PR changes the
      version to one that is not greater than the latest tag (reuse or
      rollback).

Versions are plain X.Y.Z; tags are vX.Y.Z (other tags are ignored).
"""

import os
import re
import subprocess
import sys

SEMVER = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")


def parse(v):
    m = SEMVER.match(v)
    if not m:
        sys.exit(f"error: version {v!r} is not X.Y.Z")
    return tuple(int(x) for x in m.groups())


def latest_tag():
    out = subprocess.run(
        ["git", "tag", "-l", "v*"], check=True, capture_output=True, text=True
    ).stdout.split()
    versions = [parse(t[1:]) for t in out if SEMVER.match(t[1:])]
    return max(versions) if versions else None


def fmt(t):
    return ".".join(map(str, t)) if t else "none"


def output(key, value):
    print(f"{key}={value}")
    path = os.environ.get("GITHUB_OUTPUT")
    if path:
        with open(path, "a") as f:
            f.write(f"{key}={value}\n")


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("release", "pr"):
        sys.exit(__doc__)
    mode, version = sys.argv[1], parse(sys.argv[2])
    latest = latest_tag()
    print(f"version={fmt(version)} latest_tag=v{fmt(latest)}")

    if mode == "release":
        tags = subprocess.run(
            ["git", "tag", "-l", f"v{fmt(version)}"],
            check=True,
            capture_output=True,
            text=True,
        ).stdout.split()
        if tags:
            output("release", "false")
            print(f"v{fmt(version)} already tagged: nothing to release")
        elif latest and version < latest:
            sys.exit(
                f"error: version {fmt(version)} is below the latest tag "
                f"v{fmt(latest)} (rollback)"
            )
        else:
            output("release", "true")
        return

    base = parse(sys.argv[3])
    if latest and version < latest:
        sys.exit(
            f"error: version {fmt(version)} is below the latest tag v{fmt(latest)}"
        )
    if version != base and latest and version <= latest:
        sys.exit(
            f"error: this PR changes the version to {fmt(version)}, which is "
            f"not greater than the latest tag v{fmt(latest)}"
        )
    print("ok")


main()
