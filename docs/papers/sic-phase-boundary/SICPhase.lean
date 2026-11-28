import Mathlib

/-! PP-0010, v0.1. Unbuilt Lean/Mathlib source.
The scalar lemmas are proof scripts, not claimed kernel-checked.
The matrix-level declarations ending in Statement are definitions of proof
obligations, not assumed axioms or proved theorems.
-/

noncomputable section
namespace SICPhase
open scoped Matrix

theorem hermite_factor (r t : ℝ) :
    2 * t^2 * (1+t)^2 + (r^2-t^2)*(1+t)^2 -
        (r^2-t^2)^2 - 2*t*(1+t)^2*r =
      (1-r)*(r-t)^2*(r+1+2*t) := by
  ring

theorem hermite_majorant_numerator (r t : ℝ)
    (hr0 : 0 ≤ r) (hr1 : r ≤ 1) (ht : 0 < t) :
    0 ≤ 2*t^2*(1+t)^2 + (r^2-t^2)*(1+t)^2 -
        (r^2-t^2)^2 - 2*t*(1+t)^2*r := by
  rw [hermite_factor]
  exact mul_nonneg
    (mul_nonneg (sub_nonneg.mpr hr1) (sq_nonneg (r-t)))
    (by linarith)

theorem primal_coefficient (s : ℝ) :
    s^2*(s^2-1) + 2*s*(1-s) =
      (s^2-1)^2 - (s-1)^2 := by
  ring

theorem dual_coefficient (s : ℝ) :
    (1+s*((s^2-1)-1))^2 =
      (s^2-1)^3 - ((s^2-1)-1)*(s-1)^2 := by
  ring

abbrev PhaseMatrix (d : ℕ) :=
  Matrix (Fin (d*d)) (Fin (d*d)) ℂ
abbrev PhaseVector (d : ℕ) := Fin (d*d) → ℂ

def phaseAtom {d : ℕ} (z : PhaseVector d) : PhaseMatrix d :=
  fun i j => z i * star (z j)

def isPhase {d : ℕ} (z : PhaseVector d) : Prop :=
  ∀ i, ‖z i‖ = 1

def phaseHull (d : ℕ) : Set (PhaseMatrix d) :=
  convexHull ℝ {A | ∃ z : PhaseVector d, isPhase z ∧ A = phaseAtom z}

def sicGram (d : ℕ) (C : PhaseMatrix d) : Prop :=
  Matrix.conjTranspose C = C ∧
  C * C = (d : ℂ) • C ∧
  (∀ i, C i i = 1) ∧
  (∀ i j, i ≠ j → ‖C i j‖ ^ 2 = 1 / ((d : ℝ) + 1))

def vcrit (d : ℕ) : ℝ :=
  1 - (Real.sqrt ((d : ℝ) + 1) - 1)^2 / (d : ℝ)^2

def bcrit (d : ℕ) : ℝ :=
  vcrit d + (1-vcrit d)/(d : ℝ)

def radial {d : ℕ} (C : PhaseMatrix d) (v : ℝ) : PhaseMatrix d :=
  (v : ℂ) • C + ((1-v : ℝ) : ℂ) • (1 : PhaseMatrix d)

def phaseColumns {d : ℕ} (C : PhaseMatrix d) : PhaseMatrix d :=
  (Real.sqrt ((d : ℝ) + 1) : ℂ) • C +
    ((1-Real.sqrt ((d : ℝ) + 1) : ℝ) : ℂ) • (1 : PhaseMatrix d)

def projector {d : ℕ} (C : PhaseMatrix d) : PhaseMatrix d :=
  (1/(d : ℂ)) • C

def acceptance {d : ℕ} (C A : PhaseMatrix d) : ℝ :=
  (Matrix.trace (projector C * A)).re / ((d*d : ℕ) : ℝ)

/-- Main theorem goal: exact radial membership. Not yet formally proved. -/
def radialStatement (d : ℕ) (C : PhaseMatrix d) : Prop :=
  2 ≤ d → sicGram d C → ∀ v : ℝ, 0 ≤ v → v ≤ 1 →
    (radial C v ∈ phaseHull d ↔ v ≤ vcrit d)

/-- Dual witness and equality classification for individual phase atoms. -/
def supportStatement (d : ℕ) (C : PhaseMatrix d) : Prop :=
  2 ≤ d → sicGram d C → ∀ z : PhaseVector d, isPhase z →
    acceptance C (phaseAtom z) ≤ bcrit d ∧
    (acceptance C (phaseAtom z) = bcrit d ↔
      ∃ j : Fin (d*d), phaseAtom z = phaseAtom (fun i => phaseColumns C i j))

/-- Explicit primal matrix certificate and unit-modulus columns. -/
def certificateStatement (d : ℕ) (C : PhaseMatrix d) : Prop :=
  2 ≤ d → sicGram d C →
    (∀ j : Fin (d*d), isPhase (fun i => phaseColumns C i j)) ∧
    phaseColumns C * Matrix.conjTranspose (phaseColumns C) =
      ((d*d : ℕ) : ℂ) • radial C (vcrit d)

/-- Uniqueness after equality classification reduces the decomposition
    to weights on these columns. -/
def weightsStatement (d : ℕ) (C : PhaseMatrix d) : Prop :=
  2 ≤ d → sicGram d C → ∀ w : Fin (d*d) → ℝ,
    phaseColumns C * Matrix.diagonal (fun j => (w j : ℂ)) *
        Matrix.conjTranspose (phaseColumns C) = radial C (vcrit d) →
    ∀ j, w j = 1 / ((d*d : ℕ) : ℝ)

end SICPhase
