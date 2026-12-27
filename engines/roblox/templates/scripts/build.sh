#!/usr/bin/env bash
# Tier 0 Deterministic Build, Lint, Test, Geometry, Asset & Versioned Release Gate
# Usage: ./scripts/build.sh v0.1
set -euo pipefail

VERSION="${1:-}"
if [[ -z "$VERSION" ]]; then
  echo "ERROR: Provide a semantic version tag (e.g., ./scripts/build.sh v0.1)" >&2
  exit 1
fi

PROJECT_NAME="${PROJECT_NAME:-game}"
OUT_DIR="builds"
OUT_FILE="${OUT_DIR}/${PROJECT_NAME}-${VERSION}.rbxl"
LOG_FILE="${OUT_DIR}/RELEASE_LOG.jsonl"
mkdir -p "$OUT_DIR"

# Protocol 4: Never-Overwrite Immutable Versioned Builds
if [[ -e "$OUT_FILE" ]]; then
  echo "ERROR: Refusing to overwrite existing immutable build: $OUT_FILE" >&2
  echo "Increment the version (e.g., v0.2) instead." >&2
  exit 1
fi

echo "=== [1/7] StyLua Format Check ==="
if command -v stylua >/dev/null 2>&1 && [[ -d src ]]; then
  stylua --check src
else
  echo "SKIP: stylua or src/ not present yet"
fi

echo "=== [2/7] Selene Static Lint ==="
if command -v selene >/dev/null 2>&1 && [[ -d src ]]; then
  selene src
else
  echo "SKIP: selene or src/ not present yet"
fi

echo "=== [3/7] Strict Luau Type Check (luau-analyze) ==="
if command -v luau-analyze >/dev/null 2>&1 && [[ -d src ]]; then
  luau-analyze src
else
  echo "SKIP: luau-analyze not installed"
fi

echo "=== [4/7] Asset Upload-Status Check (Protocol 6: No rbxassetid://0 placeholders) ==="
if [[ -d src ]]; then
  if grep -rnE 'rbxassetid://0([^0-9]|$)' src >/dev/null 2>&1; then
    echo "ERROR: Found placeholder rbxassetid://0 in src/ — upload assets or use baked native geometry!" >&2
    grep -rnE 'rbxassetid://0([^0-9]|$)' src >&2
    exit 1
  fi
fi

echo "=== [5/7] Headless Lune Unit, Balance & Geometry/Performance Gates ==="
if command -v lune >/dev/null 2>&1; then
  if [[ -f tests/run_tests.luau ]]; then
    lune run tests/run_tests.luau
  fi
  if [[ -f tests/run.luau ]]; then
    lune run tests/run.luau
  elif [[ -f tests/test_boot_integrity.luau ]]; then
    lune run tests/test_boot_integrity.luau
  fi
  if [[ -f tools/geometry_and_perf_gate.luau ]]; then
    lune run tools/geometry_and_perf_gate.luau
  fi
else
  echo "SKIP: lune not installed"
fi

echo "=== [6/7] Rojo Build -> Immutable Artifact ($OUT_FILE) ==="
if command -v rojo >/dev/null 2>&1 && [[ -f default.project.json ]]; then
  rojo build default.project.json -o "$OUT_FILE"
else
  echo "ERROR: rojo or default.project.json missing; cannot build $OUT_FILE" >&2
  exit 1
fi

# Tier 0 Boot-Integrity Gate on the built place: (c) SpawnLocations only in the Lobby,
# (d) Main Script / LocalScript enabled. See tests/test_boot_integrity.luau.
if command -v lune >/dev/null 2>&1 && [[ -f tests/test_boot_integrity.luau ]]; then
  echo "=== [6b/7] Boot-Integrity Gate on $OUT_FILE ==="
  lune run tests/test_boot_integrity.luau -- . "$OUT_FILE"
fi

echo "=== [7/7] SHA-256 Tamper-Evident Release Log (Protocol 8) ==="
SHA256="$(sha256sum "$OUT_FILE" | awk '{print $1}')"
GIT_SHA="$(git rev-parse --short HEAD 2>/dev/null || echo 'no-git')"
TIMESTAMP="$(date -u +'%Y-%m-%dT%H:%M:%SZ')"
printf '{"timestamp":"%s","version":"%s","git_sha":"%s","artifact":"%s","sha256":"%s"}\n' \
  "$TIMESTAMP" "$VERSION" "$GIT_SHA" "$OUT_FILE" "$SHA256" >> "$LOG_FILE"

echo ""
echo "BUILD PASSED: $OUT_FILE (sha256: $SHA256)"
echo "REMINDER (Protocol 5 - Playtest & Legibility Gate):"
echo "  Automated green != player ready. Before handing off, verify:"
echo "  1. Spawn-view sightlines (objective clear in < 5 seconds)"
echo "  2. Sign facing & phone readability (touch targets >= 48 px)"
echo "  3. NPC spawns, continuous paths, and walk animations"
echo "  4. First-60-second concrete reward (FTUE)"
