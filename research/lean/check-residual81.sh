#!/usr/bin/env bash
# Clean, dependency-pinned replay; no Mathlib needed.
set -euo pipefail
src="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
cp "$src/PP0008Bridge.lean" "$src/PP0008Rectangle.lean" "$work/"
cd "$work"
export LEAN_PATH="$work"
elan="${ELAN:-$HOME/.elan/bin/elan}"
toolchain=leanprover/lean4:v4.19.0
"$elan" run "$toolchain" lean --version
"$elan" run "$toolchain" lean -o PP0008Bridge.olean PP0008Bridge.lean 2>&1 | tee bridge.log
"$elan" run "$toolchain" lean -o PP0008Rectangle.olean PP0008Rectangle.lean 2>&1 | tee rectangle.log
cat > Audit.lean <<'LEAN'
import PP0008Rectangle
set_option warningAsError true
open PP0008
-- Independently spell out the termination and bridge predicates.
example :
    (∀ n : Nat, 0 < n → ∃ k : Nat, run k n = 1) ↔
      (∀ z : Nat, z % 3 = 2 → z % 81 ≠ 80 →
        ∃ a b : Nat, run a z = run b (6*z+1)) :=
  collatz_iff_residual81
#print axioms PP0008.collatz_iff_residual81
LEAN
"$elan" run "$toolchain" lean Audit.lean 2>&1 | tee audit.log
python3 - <<'PY'
import re
from pathlib import Path
allowed = {"propext", "Quot.sound", "Classical.choice"}
for source, output, expected in [
    ("PP0008Bridge.lean", "bridge.log", 16),
    ("PP0008Rectangle.lean", "rectangle.log", 18),
]:
    src = Path(source).read_text()
    log = Path(output).read_text()
    names = re.findall(r"^#print axioms (\w+)", src, re.M)
    assert len(names) == expected and len(set(names)) == expected, (source, names)
    if expected == 18:
        assert set(names) == set(re.findall(r"^theorem\s+(\w+)", src, re.M))
        assert not re.search(r"\b(sorry|admit|axiom)\b", src)
    assert "sorryAx" not in log and "declaration uses 'sorry'" not in log
    for name in names:
        m = re.search(
            r"'PP0008\." + re.escape(name)
            + r"' (does not depend on any axioms|depends on axioms: \[([^\]]*)\])",
            log,
        )
        assert m, (source, name)
        axioms = set(filter(None, (m.group(2) or "").replace(" ", "").split(",")))
        assert axioms <= allowed, (name, axioms)
    print(f"PASS: {expected} audited declarations in {source}")
assert "sorryAx" not in Path("audit.log").read_text()
print("PASS: expanded termination/meeting specification typechecks")
PY
