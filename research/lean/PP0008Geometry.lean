import Lean.Elab.Tactic.Omega

/-! PP-0008 affine coalescence geometry. Candidate source; CI build and axiom
audit required before certification. The 36 concrete charts are generated
from the complete bounded two-arm arithmetic atlas (10 steps per arm).
The Lean declarations certify soundness, not completeness of enumeration. -/
set_option warningAsError true
namespace PP0008Geometry

def T (n : Nat) : Nat :=
  if n % 2 = 0 then n / 2 else (3*n+1)/2

def run : Nat → Nat → Nat
  | 0, n => n
  | k+1, n => run k (T n)

structure Chart where
  x0 : Nat
  dx : Nat
  y0 : Nat
  dy : Nat
  a : Nat
  b : Nat

def Valid (c : Chart) : Prop :=
  0 < c.y0 ∧ c.y0 < c.x0 ∧ 0 < c.dy ∧ c.dy ≤ c.dx ∧
  ∀ t : Nat, run c.a (c.x0+c.dx*t) = run c.b (c.y0+c.dy*t)

def Covers (c : Chart) (n : Nat) : Prop :=
  ∃ t : Nat, n = c.x0+c.dx*t

def SmallerMeeting (n : Nat) : Prop :=
  ∃ m a b : Nat, 0 < m ∧ m < n ∧ run a n = run b m

theorem chart_sound (c : Chart) (h : Valid c) (n : Nat) (hit : Covers c n) :
    SmallerMeeting n := by
  obtain ⟨hy, hxy, _, hd, he⟩ := h
  obtain ⟨t, rfl⟩ := hit
  have hm := Nat.mul_le_mul_right t hd
  exact ⟨c.y0+c.dy*t, c.a, c.b, by omega, by omega, he t⟩

def Term (n : Nat) : Prop := ∃ k : Nat, run k n = 1

theorem run_add (a b n : Nat) : run (a+b) n = run b (run a n) := by
  induction a generalizing n with
  | zero => simp only [Nat.zero_add, run]
  | succ a ih => simpa only [Nat.succ_add, run] using ih (T n)

theorem term_step (n : Nat) (h : Term n) : Term (T n) := by
  obtain ⟨k,hk⟩ := h
  cases k with
  | zero =>
    change n = 1 at hk
    subst n
    exact ⟨1, by decide⟩
  | succ k => exact ⟨k,hk⟩

theorem term_run (k n : Nat) (h : Term n) : Term (run k n) := by
  induction k generalizing n with
  | zero => exact h
  | succ k ih =>
    change Term (run k (T n))
    exact ih (T n) (term_step n h)

theorem term_of_run (k n : Nat) (h : Term (run k n)) : Term n := by
  obtain ⟨j,hj⟩ := h
  exact ⟨k+j, by rw [run_add,hj]⟩

theorem smaller_meeting_term (n : Nat) (h : SmallerMeeting n)
    (below : ∀ m, 0<m → m<n → Term m) : Term n := by
  obtain ⟨m,a,b,hm,lt,eq⟩ := h
  apply term_of_run a n
  rw [eq]
  exact term_run b m (below m hm lt)

def Covered (cs : List Chart) (n : Nat) : Prop :=
  ∃ c ∈ cs, Covers c n

theorem atlas_reduction (cs : List Chart) (sound : ∀ c ∈ cs, Valid c) :
    (∀ n, 0<n → Term n) ↔
    (∀ n, 0<n → ¬ Covered cs n → Term n) := by
  constructor
  · intro h n hn _
    exact h n hn
  · intro residual
    have aux : ∀ bound n : Nat, n<bound → 0<n → Term n := by
      intro bound
      induction bound with
      | zero => intro n h _; omega
      | succ bound ih =>
        intro n h hn
        by_cases hc : Covered cs n
        · obtain ⟨c,mem,hit⟩ := hc
          apply smaller_meeting_term n (chart_sound c (sound c mem) n hit)
          intro m hm lt
          exact ih m (by omega) hm
        · exact residual n hn hc
    intro n hn
    exact aux (n+1) n (by omega) hn

def c00 : Chart := ⟨2,2,1,1,1,0⟩

theorem c00_valid : Valid c00 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (2 + 2 * t) = 1 + 1 * t := by
    unfold T
    split <;> omega
  change T (2 + 2 * t) = 1 + 1 * t
  rw [l0]

def c01 : Chart := ⟨2,3,1,2,0,1⟩

theorem c01_valid : Valid c01 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have r0 : T (1 + 2 * t) = 2 + 3 * t := by
    unfold T
    split <;> omega
  change 2 + 3 * t = T (1 + 2 * t)
  rw [r0]

def c02 : Chart := ⟨5,4,4,3,2,0⟩

theorem c02_valid : Valid c02 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (5 + 4 * t) = 8 + 6 * t := by
    unfold T
    split <;> omega
  have l1 : T (8 + 6 * t) = 4 + 3 * t := by
    unfold T
    split <;> omega
  change T (T (5 + 4 * t)) = 4 + 3 * t
  rw [l0, l1]

def c03 : Chart := ⟨4,9,3,8,0,3⟩

theorem c03_valid : Valid c03 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have r0 : T (3 + 8 * t) = 5 + 12 * t := by
    unfold T
    split <;> omega
  have r1 : T (5 + 12 * t) = 8 + 18 * t := by
    unfold T
    split <;> omega
  have r2 : T (8 + 18 * t) = 4 + 9 * t := by
    unfold T
    split <;> omega
  change 4 + 9 * t = T (T (T (3 + 8 * t)))
  rw [r0, r1, r2]

def c04 : Chart := ⟨3,16,2,9,4,0⟩

theorem c04_valid : Valid c04 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (3 + 16 * t) = 5 + 24 * t := by
    unfold T
    split <;> omega
  have l1 : T (5 + 24 * t) = 8 + 36 * t := by
    unfold T
    split <;> omega
  have l2 : T (8 + 36 * t) = 4 + 18 * t := by
    unfold T
    split <;> omega
  have l3 : T (4 + 18 * t) = 2 + 9 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (3 + 16 * t)))) = 2 + 9 * t
  rw [l0, l1, l2, l3]

def c05 : Chart := ⟨11,32,10,27,5,0⟩

theorem c05_valid : Valid c05 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (11 + 32 * t) = 17 + 48 * t := by
    unfold T
    split <;> omega
  have l1 : T (17 + 48 * t) = 26 + 72 * t := by
    unfold T
    split <;> omega
  have l2 : T (26 + 72 * t) = 13 + 36 * t := by
    unfold T
    split <;> omega
  have l3 : T (13 + 36 * t) = 20 + 54 * t := by
    unfold T
    split <;> omega
  have l4 : T (20 + 54 * t) = 10 + 27 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (T (11 + 32 * t))))) = 10 + 27 * t
  rw [l0, l1, l2, l3, l4]

def c06 : Chart := ⟨23,32,20,27,5,0⟩

theorem c06_valid : Valid c06 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (23 + 32 * t) = 35 + 48 * t := by
    unfold T
    split <;> omega
  have l1 : T (35 + 48 * t) = 53 + 72 * t := by
    unfold T
    split <;> omega
  have l2 : T (53 + 72 * t) = 80 + 108 * t := by
    unfold T
    split <;> omega
  have l3 : T (80 + 108 * t) = 40 + 54 * t := by
    unfold T
    split <;> omega
  have l4 : T (40 + 54 * t) = 20 + 27 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (T (23 + 32 * t))))) = 20 + 27 * t
  rw [l0, l1, l2, l3, l4]

def c07 : Chart := ⟨15,64,13,54,6,1⟩

theorem c07_valid : Valid c07 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (15 + 64 * t) = 23 + 96 * t := by
    unfold T
    split <;> omega
  have l1 : T (23 + 96 * t) = 35 + 144 * t := by
    unfold T
    split <;> omega
  have l2 : T (35 + 144 * t) = 53 + 216 * t := by
    unfold T
    split <;> omega
  have l3 : T (53 + 216 * t) = 80 + 324 * t := by
    unfold T
    split <;> omega
  have l4 : T (80 + 324 * t) = 40 + 162 * t := by
    unfold T
    split <;> omega
  have l5 : T (40 + 162 * t) = 20 + 81 * t := by
    unfold T
    split <;> omega
  have r0 : T (13 + 54 * t) = 20 + 81 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (T (T (15 + 64 * t)))))) = T (13 + 54 * t)
  rw [l0, l1, l2, l3, l4, l5, r0]

def c08 : Chart := ⟨10,81,7,64,0,6⟩

theorem c08_valid : Valid c08 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have r0 : T (7 + 64 * t) = 11 + 96 * t := by
    unfold T
    split <;> omega
  have r1 : T (11 + 96 * t) = 17 + 144 * t := by
    unfold T
    split <;> omega
  have r2 : T (17 + 144 * t) = 26 + 216 * t := by
    unfold T
    split <;> omega
  have r3 : T (26 + 216 * t) = 13 + 108 * t := by
    unfold T
    split <;> omega
  have r4 : T (13 + 108 * t) = 20 + 162 * t := by
    unfold T
    split <;> omega
  have r5 : T (20 + 162 * t) = 10 + 81 * t := by
    unfold T
    split <;> omega
  change 10 + 81 * t = T (T (T (T (T (T (7 + 64 * t))))))
  rw [r0, r1, r2, r3, r4, r5]

def c09 : Chart := ⟨7,128,5,81,7,0⟩

theorem c09_valid : Valid c09 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (7 + 128 * t) = 11 + 192 * t := by
    unfold T
    split <;> omega
  have l1 : T (11 + 192 * t) = 17 + 288 * t := by
    unfold T
    split <;> omega
  have l2 : T (17 + 288 * t) = 26 + 432 * t := by
    unfold T
    split <;> omega
  have l3 : T (26 + 432 * t) = 13 + 216 * t := by
    unfold T
    split <;> omega
  have l4 : T (13 + 216 * t) = 20 + 324 * t := by
    unfold T
    split <;> omega
  have l5 : T (20 + 324 * t) = 10 + 162 * t := by
    unfold T
    split <;> omega
  have l6 : T (10 + 162 * t) = 5 + 81 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (T (T (T (7 + 128 * t))))))) = 5 + 81 * t
  rw [l0, l1, l2, l3, l4, l5, l6]

def c10 : Chart := ⟨59,128,38,81,7,0⟩

theorem c10_valid : Valid c10 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (59 + 128 * t) = 89 + 192 * t := by
    unfold T
    split <;> omega
  have l1 : T (89 + 192 * t) = 134 + 288 * t := by
    unfold T
    split <;> omega
  have l2 : T (134 + 288 * t) = 67 + 144 * t := by
    unfold T
    split <;> omega
  have l3 : T (67 + 144 * t) = 101 + 216 * t := by
    unfold T
    split <;> omega
  have l4 : T (101 + 216 * t) = 152 + 324 * t := by
    unfold T
    split <;> omega
  have l5 : T (152 + 324 * t) = 76 + 162 * t := by
    unfold T
    split <;> omega
  have l6 : T (76 + 162 * t) = 38 + 81 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (T (T (T (59 + 128 * t))))))) = 38 + 81 * t
  rw [l0, l1, l2, l3, l4, l5, l6]

def c11 : Chart := ⟨95,128,71,96,7,5⟩

theorem c11_valid : Valid c11 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (95 + 128 * t) = 143 + 192 * t := by
    unfold T
    split <;> omega
  have l1 : T (143 + 192 * t) = 215 + 288 * t := by
    unfold T
    split <;> omega
  have l2 : T (215 + 288 * t) = 323 + 432 * t := by
    unfold T
    split <;> omega
  have l3 : T (323 + 432 * t) = 485 + 648 * t := by
    unfold T
    split <;> omega
  have l4 : T (485 + 648 * t) = 728 + 972 * t := by
    unfold T
    split <;> omega
  have l5 : T (728 + 972 * t) = 364 + 486 * t := by
    unfold T
    split <;> omega
  have l6 : T (364 + 486 * t) = 182 + 243 * t := by
    unfold T
    split <;> omega
  have r0 : T (71 + 96 * t) = 107 + 144 * t := by
    unfold T
    split <;> omega
  have r1 : T (107 + 144 * t) = 161 + 216 * t := by
    unfold T
    split <;> omega
  have r2 : T (161 + 216 * t) = 242 + 324 * t := by
    unfold T
    split <;> omega
  have r3 : T (242 + 324 * t) = 121 + 162 * t := by
    unfold T
    split <;> omega
  have r4 : T (121 + 162 * t) = 182 + 243 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (T (T (T (95 + 128 * t))))))) = T (T (T (T (T (71 + 96 * t)))))
  rw [l0, l1, l2, l3, l4, l5, l6, r0, r1, r2, r3, r4]

def c12 : Chart := ⟨39,256,38,243,8,0⟩

theorem c12_valid : Valid c12 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (39 + 256 * t) = 59 + 384 * t := by
    unfold T
    split <;> omega
  have l1 : T (59 + 384 * t) = 89 + 576 * t := by
    unfold T
    split <;> omega
  have l2 : T (89 + 576 * t) = 134 + 864 * t := by
    unfold T
    split <;> omega
  have l3 : T (134 + 864 * t) = 67 + 432 * t := by
    unfold T
    split <;> omega
  have l4 : T (67 + 432 * t) = 101 + 648 * t := by
    unfold T
    split <;> omega
  have l5 : T (101 + 648 * t) = 152 + 972 * t := by
    unfold T
    split <;> omega
  have l6 : T (152 + 972 * t) = 76 + 486 * t := by
    unfold T
    split <;> omega
  have l7 : T (76 + 486 * t) = 38 + 243 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (T (T (T (T (39 + 256 * t)))))))) = 38 + 243 * t
  rw [l0, l1, l2, l3, l4, l5, l6, l7]

def c13 : Chart := ⟨63,256,47,192,8,6⟩

theorem c13_valid : Valid c13 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (63 + 256 * t) = 95 + 384 * t := by
    unfold T
    split <;> omega
  have l1 : T (95 + 384 * t) = 143 + 576 * t := by
    unfold T
    split <;> omega
  have l2 : T (143 + 576 * t) = 215 + 864 * t := by
    unfold T
    split <;> omega
  have l3 : T (215 + 864 * t) = 323 + 1296 * t := by
    unfold T
    split <;> omega
  have l4 : T (323 + 1296 * t) = 485 + 1944 * t := by
    unfold T
    split <;> omega
  have l5 : T (485 + 1944 * t) = 728 + 2916 * t := by
    unfold T
    split <;> omega
  have l6 : T (728 + 2916 * t) = 364 + 1458 * t := by
    unfold T
    split <;> omega
  have l7 : T (364 + 1458 * t) = 182 + 729 * t := by
    unfold T
    split <;> omega
  have r0 : T (47 + 192 * t) = 71 + 288 * t := by
    unfold T
    split <;> omega
  have r1 : T (71 + 288 * t) = 107 + 432 * t := by
    unfold T
    split <;> omega
  have r2 : T (107 + 432 * t) = 161 + 648 * t := by
    unfold T
    split <;> omega
  have r3 : T (161 + 648 * t) = 242 + 972 * t := by
    unfold T
    split <;> omega
  have r4 : T (242 + 972 * t) = 121 + 486 * t := by
    unfold T
    split <;> omega
  have r5 : T (121 + 486 * t) = 182 + 729 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (T (T (T (T (63 + 256 * t)))))))) = T (T (T (T (T (T (47 + 192 * t))))))
  rw [l0, l1, l2, l3, l4, l5, l6, l7, r0, r1, r2, r3, r4, r5]

def c14 : Chart := ⟨123,256,118,243,8,0⟩

theorem c14_valid : Valid c14 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (123 + 256 * t) = 185 + 384 * t := by
    unfold T
    split <;> omega
  have l1 : T (185 + 384 * t) = 278 + 576 * t := by
    unfold T
    split <;> omega
  have l2 : T (278 + 576 * t) = 139 + 288 * t := by
    unfold T
    split <;> omega
  have l3 : T (139 + 288 * t) = 209 + 432 * t := by
    unfold T
    split <;> omega
  have l4 : T (209 + 432 * t) = 314 + 648 * t := by
    unfold T
    split <;> omega
  have l5 : T (314 + 648 * t) = 157 + 324 * t := by
    unfold T
    split <;> omega
  have l6 : T (157 + 324 * t) = 236 + 486 * t := by
    unfold T
    split <;> omega
  have l7 : T (236 + 486 * t) = 118 + 243 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (T (T (T (T (123 + 256 * t)))))))) = 118 + 243 * t
  rw [l0, l1, l2, l3, l4, l5, l6, l7]

def c15 : Chart := ⟨175,256,167,243,8,0⟩

theorem c15_valid : Valid c15 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (175 + 256 * t) = 263 + 384 * t := by
    unfold T
    split <;> omega
  have l1 : T (263 + 384 * t) = 395 + 576 * t := by
    unfold T
    split <;> omega
  have l2 : T (395 + 576 * t) = 593 + 864 * t := by
    unfold T
    split <;> omega
  have l3 : T (593 + 864 * t) = 890 + 1296 * t := by
    unfold T
    split <;> omega
  have l4 : T (890 + 1296 * t) = 445 + 648 * t := by
    unfold T
    split <;> omega
  have l5 : T (445 + 648 * t) = 668 + 972 * t := by
    unfold T
    split <;> omega
  have l6 : T (668 + 972 * t) = 334 + 486 * t := by
    unfold T
    split <;> omega
  have l7 : T (334 + 486 * t) = 167 + 243 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (T (T (T (T (175 + 256 * t)))))))) = 167 + 243 * t
  rw [l0, l1, l2, l3, l4, l5, l6, l7]

def c16 : Chart := ⟨199,256,190,243,8,0⟩

theorem c16_valid : Valid c16 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (199 + 256 * t) = 299 + 384 * t := by
    unfold T
    split <;> omega
  have l1 : T (299 + 384 * t) = 449 + 576 * t := by
    unfold T
    split <;> omega
  have l2 : T (449 + 576 * t) = 674 + 864 * t := by
    unfold T
    split <;> omega
  have l3 : T (674 + 864 * t) = 337 + 432 * t := by
    unfold T
    split <;> omega
  have l4 : T (337 + 432 * t) = 506 + 648 * t := by
    unfold T
    split <;> omega
  have l5 : T (506 + 648 * t) = 253 + 324 * t := by
    unfold T
    split <;> omega
  have l6 : T (253 + 324 * t) = 380 + 486 * t := by
    unfold T
    split <;> omega
  have l7 : T (380 + 486 * t) = 190 + 243 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (T (T (T (T (199 + 256 * t)))))))) = 190 + 243 * t
  rw [l0, l1, l2, l3, l4, l5, l6, l7]

def c17 : Chart := ⟨219,256,209,243,8,0⟩

theorem c17_valid : Valid c17 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (219 + 256 * t) = 329 + 384 * t := by
    unfold T
    split <;> omega
  have l1 : T (329 + 384 * t) = 494 + 576 * t := by
    unfold T
    split <;> omega
  have l2 : T (494 + 576 * t) = 247 + 288 * t := by
    unfold T
    split <;> omega
  have l3 : T (247 + 288 * t) = 371 + 432 * t := by
    unfold T
    split <;> omega
  have l4 : T (371 + 432 * t) = 557 + 648 * t := by
    unfold T
    split <;> omega
  have l5 : T (557 + 648 * t) = 836 + 972 * t := by
    unfold T
    split <;> omega
  have l6 : T (836 + 972 * t) = 418 + 486 * t := by
    unfold T
    split <;> omega
  have l7 : T (418 + 486 * t) = 209 + 243 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (T (T (T (T (219 + 256 * t)))))))) = 209 + 243 * t
  rw [l0, l1, l2, l3, l4, l5, l6, l7]

def c18 : Chart := ⟨287,512,273,486,9,1⟩

theorem c18_valid : Valid c18 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (287 + 512 * t) = 431 + 768 * t := by
    unfold T
    split <;> omega
  have l1 : T (431 + 768 * t) = 647 + 1152 * t := by
    unfold T
    split <;> omega
  have l2 : T (647 + 1152 * t) = 971 + 1728 * t := by
    unfold T
    split <;> omega
  have l3 : T (971 + 1728 * t) = 1457 + 2592 * t := by
    unfold T
    split <;> omega
  have l4 : T (1457 + 2592 * t) = 2186 + 3888 * t := by
    unfold T
    split <;> omega
  have l5 : T (2186 + 3888 * t) = 1093 + 1944 * t := by
    unfold T
    split <;> omega
  have l6 : T (1093 + 1944 * t) = 1640 + 2916 * t := by
    unfold T
    split <;> omega
  have l7 : T (1640 + 2916 * t) = 820 + 1458 * t := by
    unfold T
    split <;> omega
  have l8 : T (820 + 1458 * t) = 410 + 729 * t := by
    unfold T
    split <;> omega
  have r0 : T (273 + 486 * t) = 410 + 729 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (T (T (T (T (T (287 + 512 * t))))))))) = T (273 + 486 * t)
  rw [l0, l1, l2, l3, l4, l5, l6, l7, l8, r0]

def c19 : Chart := ⟨367,512,349,486,9,1⟩

theorem c19_valid : Valid c19 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (367 + 512 * t) = 551 + 768 * t := by
    unfold T
    split <;> omega
  have l1 : T (551 + 768 * t) = 827 + 1152 * t := by
    unfold T
    split <;> omega
  have l2 : T (827 + 1152 * t) = 1241 + 1728 * t := by
    unfold T
    split <;> omega
  have l3 : T (1241 + 1728 * t) = 1862 + 2592 * t := by
    unfold T
    split <;> omega
  have l4 : T (1862 + 2592 * t) = 931 + 1296 * t := by
    unfold T
    split <;> omega
  have l5 : T (931 + 1296 * t) = 1397 + 1944 * t := by
    unfold T
    split <;> omega
  have l6 : T (1397 + 1944 * t) = 2096 + 2916 * t := by
    unfold T
    split <;> omega
  have l7 : T (2096 + 2916 * t) = 1048 + 1458 * t := by
    unfold T
    split <;> omega
  have l8 : T (1048 + 1458 * t) = 524 + 729 * t := by
    unfold T
    split <;> omega
  have r0 : T (349 + 486 * t) = 524 + 729 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (T (T (T (T (T (367 + 512 * t))))))))) = T (349 + 486 * t)
  rw [l0, l1, l2, l3, l4, l5, l6, l7, l8, r0]

def c20 : Chart := ⟨383,512,287,384,9,7⟩

theorem c20_valid : Valid c20 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (383 + 512 * t) = 575 + 768 * t := by
    unfold T
    split <;> omega
  have l1 : T (575 + 768 * t) = 863 + 1152 * t := by
    unfold T
    split <;> omega
  have l2 : T (863 + 1152 * t) = 1295 + 1728 * t := by
    unfold T
    split <;> omega
  have l3 : T (1295 + 1728 * t) = 1943 + 2592 * t := by
    unfold T
    split <;> omega
  have l4 : T (1943 + 2592 * t) = 2915 + 3888 * t := by
    unfold T
    split <;> omega
  have l5 : T (2915 + 3888 * t) = 4373 + 5832 * t := by
    unfold T
    split <;> omega
  have l6 : T (4373 + 5832 * t) = 6560 + 8748 * t := by
    unfold T
    split <;> omega
  have l7 : T (6560 + 8748 * t) = 3280 + 4374 * t := by
    unfold T
    split <;> omega
  have l8 : T (3280 + 4374 * t) = 1640 + 2187 * t := by
    unfold T
    split <;> omega
  have r0 : T (287 + 384 * t) = 431 + 576 * t := by
    unfold T
    split <;> omega
  have r1 : T (431 + 576 * t) = 647 + 864 * t := by
    unfold T
    split <;> omega
  have r2 : T (647 + 864 * t) = 971 + 1296 * t := by
    unfold T
    split <;> omega
  have r3 : T (971 + 1296 * t) = 1457 + 1944 * t := by
    unfold T
    split <;> omega
  have r4 : T (1457 + 1944 * t) = 2186 + 2916 * t := by
    unfold T
    split <;> omega
  have r5 : T (2186 + 2916 * t) = 1093 + 1458 * t := by
    unfold T
    split <;> omega
  have r6 : T (1093 + 1458 * t) = 1640 + 2187 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (T (T (T (T (T (383 + 512 * t))))))))) = T (T (T (T (T (T (T (287 + 384 * t)))))))
  rw [l0, l1, l2, l3, l4, l5, l6, l7, l8, r0, r1, r2, r3, r4, r5, r6]

def c21 : Chart := ⟨411,512,391,486,9,1⟩

theorem c21_valid : Valid c21 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (411 + 512 * t) = 617 + 768 * t := by
    unfold T
    split <;> omega
  have l1 : T (617 + 768 * t) = 926 + 1152 * t := by
    unfold T
    split <;> omega
  have l2 : T (926 + 1152 * t) = 463 + 576 * t := by
    unfold T
    split <;> omega
  have l3 : T (463 + 576 * t) = 695 + 864 * t := by
    unfold T
    split <;> omega
  have l4 : T (695 + 864 * t) = 1043 + 1296 * t := by
    unfold T
    split <;> omega
  have l5 : T (1043 + 1296 * t) = 1565 + 1944 * t := by
    unfold T
    split <;> omega
  have l6 : T (1565 + 1944 * t) = 2348 + 2916 * t := by
    unfold T
    split <;> omega
  have l7 : T (2348 + 2916 * t) = 1174 + 1458 * t := by
    unfold T
    split <;> omega
  have l8 : T (1174 + 1458 * t) = 587 + 729 * t := by
    unfold T
    split <;> omega
  have r0 : T (391 + 486 * t) = 587 + 729 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (T (T (T (T (T (411 + 512 * t))))))))) = T (391 + 486 * t)
  rw [l0, l1, l2, l3, l4, l5, l6, l7, l8, r0]

def c22 : Chart := ⟨487,512,463,486,9,1⟩

theorem c22_valid : Valid c22 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (487 + 512 * t) = 731 + 768 * t := by
    unfold T
    split <;> omega
  have l1 : T (731 + 768 * t) = 1097 + 1152 * t := by
    unfold T
    split <;> omega
  have l2 : T (1097 + 1152 * t) = 1646 + 1728 * t := by
    unfold T
    split <;> omega
  have l3 : T (1646 + 1728 * t) = 823 + 864 * t := by
    unfold T
    split <;> omega
  have l4 : T (823 + 864 * t) = 1235 + 1296 * t := by
    unfold T
    split <;> omega
  have l5 : T (1235 + 1296 * t) = 1853 + 1944 * t := by
    unfold T
    split <;> omega
  have l6 : T (1853 + 1944 * t) = 2780 + 2916 * t := by
    unfold T
    split <;> omega
  have l7 : T (2780 + 2916 * t) = 1390 + 1458 * t := by
    unfold T
    split <;> omega
  have l8 : T (1390 + 1458 * t) = 695 + 729 * t := by
    unfold T
    split <;> omega
  have r0 : T (463 + 486 * t) = 695 + 729 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (T (T (T (T (T (487 + 512 * t))))))))) = T (463 + 486 * t)
  rw [l0, l1, l2, l3, l4, l5, l6, l7, l8, r0]

def c23 : Chart := ⟨433,729,303,512,0,9⟩

theorem c23_valid : Valid c23 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have r0 : T (303 + 512 * t) = 455 + 768 * t := by
    unfold T
    split <;> omega
  have r1 : T (455 + 768 * t) = 683 + 1152 * t := by
    unfold T
    split <;> omega
  have r2 : T (683 + 1152 * t) = 1025 + 1728 * t := by
    unfold T
    split <;> omega
  have r3 : T (1025 + 1728 * t) = 1538 + 2592 * t := by
    unfold T
    split <;> omega
  have r4 : T (1538 + 2592 * t) = 769 + 1296 * t := by
    unfold T
    split <;> omega
  have r5 : T (769 + 1296 * t) = 1154 + 1944 * t := by
    unfold T
    split <;> omega
  have r6 : T (1154 + 1944 * t) = 577 + 972 * t := by
    unfold T
    split <;> omega
  have r7 : T (577 + 972 * t) = 866 + 1458 * t := by
    unfold T
    split <;> omega
  have r8 : T (866 + 1458 * t) = 433 + 729 * t := by
    unfold T
    split <;> omega
  change 433 + 729 * t = T (T (T (T (T (T (T (T (T (303 + 512 * t)))))))))
  rw [r0, r1, r2, r3, r4, r5, r6, r7, r8]

def c24 : Chart := ⟨604,729,423,512,0,9⟩

theorem c24_valid : Valid c24 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have r0 : T (423 + 512 * t) = 635 + 768 * t := by
    unfold T
    split <;> omega
  have r1 : T (635 + 768 * t) = 953 + 1152 * t := by
    unfold T
    split <;> omega
  have r2 : T (953 + 1152 * t) = 1430 + 1728 * t := by
    unfold T
    split <;> omega
  have r3 : T (1430 + 1728 * t) = 715 + 864 * t := by
    unfold T
    split <;> omega
  have r4 : T (715 + 864 * t) = 1073 + 1296 * t := by
    unfold T
    split <;> omega
  have r5 : T (1073 + 1296 * t) = 1610 + 1944 * t := by
    unfold T
    split <;> omega
  have r6 : T (1610 + 1944 * t) = 805 + 972 * t := by
    unfold T
    split <;> omega
  have r7 : T (805 + 972 * t) = 1208 + 1458 * t := by
    unfold T
    split <;> omega
  have r8 : T (1208 + 1458 * t) = 604 + 729 * t := by
    unfold T
    split <;> omega
  change 604 + 729 * t = T (T (T (T (T (T (T (T (T (423 + 512 * t)))))))))
  rw [r0, r1, r2, r3, r4, r5, r6, r7, r8]

def c25 : Chart := ⟨255,1024,191,768,10,8⟩

theorem c25_valid : Valid c25 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (255 + 1024 * t) = 383 + 1536 * t := by
    unfold T
    split <;> omega
  have l1 : T (383 + 1536 * t) = 575 + 2304 * t := by
    unfold T
    split <;> omega
  have l2 : T (575 + 2304 * t) = 863 + 3456 * t := by
    unfold T
    split <;> omega
  have l3 : T (863 + 3456 * t) = 1295 + 5184 * t := by
    unfold T
    split <;> omega
  have l4 : T (1295 + 5184 * t) = 1943 + 7776 * t := by
    unfold T
    split <;> omega
  have l5 : T (1943 + 7776 * t) = 2915 + 11664 * t := by
    unfold T
    split <;> omega
  have l6 : T (2915 + 11664 * t) = 4373 + 17496 * t := by
    unfold T
    split <;> omega
  have l7 : T (4373 + 17496 * t) = 6560 + 26244 * t := by
    unfold T
    split <;> omega
  have l8 : T (6560 + 26244 * t) = 3280 + 13122 * t := by
    unfold T
    split <;> omega
  have l9 : T (3280 + 13122 * t) = 1640 + 6561 * t := by
    unfold T
    split <;> omega
  have r0 : T (191 + 768 * t) = 287 + 1152 * t := by
    unfold T
    split <;> omega
  have r1 : T (287 + 1152 * t) = 431 + 1728 * t := by
    unfold T
    split <;> omega
  have r2 : T (431 + 1728 * t) = 647 + 2592 * t := by
    unfold T
    split <;> omega
  have r3 : T (647 + 2592 * t) = 971 + 3888 * t := by
    unfold T
    split <;> omega
  have r4 : T (971 + 3888 * t) = 1457 + 5832 * t := by
    unfold T
    split <;> omega
  have r5 : T (1457 + 5832 * t) = 2186 + 8748 * t := by
    unfold T
    split <;> omega
  have r6 : T (2186 + 8748 * t) = 1093 + 4374 * t := by
    unfold T
    split <;> omega
  have r7 : T (1093 + 4374 * t) = 1640 + 6561 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (T (T (T (T (T (T (255 + 1024 * t)))))))))) = T (T (T (T (T (T (T (T (191 + 768 * t))))))))
  rw [l0, l1, l2, l3, l4, l5, l6, l7, l8, l9, r0, r1, r2, r3, r4, r5, r6, r7]

def c26 : Chart := ⟨347,1024,248,729,10,0⟩

theorem c26_valid : Valid c26 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (347 + 1024 * t) = 521 + 1536 * t := by
    unfold T
    split <;> omega
  have l1 : T (521 + 1536 * t) = 782 + 2304 * t := by
    unfold T
    split <;> omega
  have l2 : T (782 + 2304 * t) = 391 + 1152 * t := by
    unfold T
    split <;> omega
  have l3 : T (391 + 1152 * t) = 587 + 1728 * t := by
    unfold T
    split <;> omega
  have l4 : T (587 + 1728 * t) = 881 + 2592 * t := by
    unfold T
    split <;> omega
  have l5 : T (881 + 2592 * t) = 1322 + 3888 * t := by
    unfold T
    split <;> omega
  have l6 : T (1322 + 3888 * t) = 661 + 1944 * t := by
    unfold T
    split <;> omega
  have l7 : T (661 + 1944 * t) = 992 + 2916 * t := by
    unfold T
    split <;> omega
  have l8 : T (992 + 2916 * t) = 496 + 1458 * t := by
    unfold T
    split <;> omega
  have l9 : T (496 + 1458 * t) = 248 + 729 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (T (T (T (T (T (T (347 + 1024 * t)))))))))) = 248 + 729 * t
  rw [l0, l1, l2, l3, l4, l5, l6, l7, l8, l9]

def c27 : Chart := ⟨423,1024,302,729,10,0⟩

theorem c27_valid : Valid c27 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (423 + 1024 * t) = 635 + 1536 * t := by
    unfold T
    split <;> omega
  have l1 : T (635 + 1536 * t) = 953 + 2304 * t := by
    unfold T
    split <;> omega
  have l2 : T (953 + 2304 * t) = 1430 + 3456 * t := by
    unfold T
    split <;> omega
  have l3 : T (1430 + 3456 * t) = 715 + 1728 * t := by
    unfold T
    split <;> omega
  have l4 : T (715 + 1728 * t) = 1073 + 2592 * t := by
    unfold T
    split <;> omega
  have l5 : T (1073 + 2592 * t) = 1610 + 3888 * t := by
    unfold T
    split <;> omega
  have l6 : T (1610 + 3888 * t) = 805 + 1944 * t := by
    unfold T
    split <;> omega
  have l7 : T (805 + 1944 * t) = 1208 + 2916 * t := by
    unfold T
    split <;> omega
  have l8 : T (1208 + 2916 * t) = 604 + 1458 * t := by
    unfold T
    split <;> omega
  have l9 : T (604 + 1458 * t) = 302 + 729 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (T (T (T (T (T (T (423 + 1024 * t)))))))))) = 302 + 729 * t
  rw [l0, l1, l2, l3, l4, l5, l6, l7, l8, l9]

def c28 : Chart := ⟨507,1024,362,729,10,0⟩

theorem c28_valid : Valid c28 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (507 + 1024 * t) = 761 + 1536 * t := by
    unfold T
    split <;> omega
  have l1 : T (761 + 1536 * t) = 1142 + 2304 * t := by
    unfold T
    split <;> omega
  have l2 : T (1142 + 2304 * t) = 571 + 1152 * t := by
    unfold T
    split <;> omega
  have l3 : T (571 + 1152 * t) = 857 + 1728 * t := by
    unfold T
    split <;> omega
  have l4 : T (857 + 1728 * t) = 1286 + 2592 * t := by
    unfold T
    split <;> omega
  have l5 : T (1286 + 2592 * t) = 643 + 1296 * t := by
    unfold T
    split <;> omega
  have l6 : T (643 + 1296 * t) = 965 + 1944 * t := by
    unfold T
    split <;> omega
  have l7 : T (965 + 1944 * t) = 1448 + 2916 * t := by
    unfold T
    split <;> omega
  have l8 : T (1448 + 2916 * t) = 724 + 1458 * t := by
    unfold T
    split <;> omega
  have l9 : T (724 + 1458 * t) = 362 + 729 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (T (T (T (T (T (T (507 + 1024 * t)))))))))) = 362 + 729 * t
  rw [l0, l1, l2, l3, l4, l5, l6, l7, l8, l9]

def c29 : Chart := ⟨539,1024,455,864,10,5⟩

theorem c29_valid : Valid c29 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (539 + 1024 * t) = 809 + 1536 * t := by
    unfold T
    split <;> omega
  have l1 : T (809 + 1536 * t) = 1214 + 2304 * t := by
    unfold T
    split <;> omega
  have l2 : T (1214 + 2304 * t) = 607 + 1152 * t := by
    unfold T
    split <;> omega
  have l3 : T (607 + 1152 * t) = 911 + 1728 * t := by
    unfold T
    split <;> omega
  have l4 : T (911 + 1728 * t) = 1367 + 2592 * t := by
    unfold T
    split <;> omega
  have l5 : T (1367 + 2592 * t) = 2051 + 3888 * t := by
    unfold T
    split <;> omega
  have l6 : T (2051 + 3888 * t) = 3077 + 5832 * t := by
    unfold T
    split <;> omega
  have l7 : T (3077 + 5832 * t) = 4616 + 8748 * t := by
    unfold T
    split <;> omega
  have l8 : T (4616 + 8748 * t) = 2308 + 4374 * t := by
    unfold T
    split <;> omega
  have l9 : T (2308 + 4374 * t) = 1154 + 2187 * t := by
    unfold T
    split <;> omega
  have r0 : T (455 + 864 * t) = 683 + 1296 * t := by
    unfold T
    split <;> omega
  have r1 : T (683 + 1296 * t) = 1025 + 1944 * t := by
    unfold T
    split <;> omega
  have r2 : T (1025 + 1944 * t) = 1538 + 2916 * t := by
    unfold T
    split <;> omega
  have r3 : T (1538 + 2916 * t) = 769 + 1458 * t := by
    unfold T
    split <;> omega
  have r4 : T (769 + 1458 * t) = 1154 + 2187 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (T (T (T (T (T (T (539 + 1024 * t)))))))))) = T (T (T (T (T (455 + 864 * t)))))
  rw [l0, l1, l2, l3, l4, l5, l6, l7, l8, l9, r0, r1, r2, r3, r4]

def c30 : Chart := ⟨583,1024,416,729,10,0⟩

theorem c30_valid : Valid c30 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (583 + 1024 * t) = 875 + 1536 * t := by
    unfold T
    split <;> omega
  have l1 : T (875 + 1536 * t) = 1313 + 2304 * t := by
    unfold T
    split <;> omega
  have l2 : T (1313 + 2304 * t) = 1970 + 3456 * t := by
    unfold T
    split <;> omega
  have l3 : T (1970 + 3456 * t) = 985 + 1728 * t := by
    unfold T
    split <;> omega
  have l4 : T (985 + 1728 * t) = 1478 + 2592 * t := by
    unfold T
    split <;> omega
  have l5 : T (1478 + 2592 * t) = 739 + 1296 * t := by
    unfold T
    split <;> omega
  have l6 : T (739 + 1296 * t) = 1109 + 1944 * t := by
    unfold T
    split <;> omega
  have l7 : T (1109 + 1944 * t) = 1664 + 2916 * t := by
    unfold T
    split <;> omega
  have l8 : T (1664 + 2916 * t) = 832 + 1458 * t := by
    unfold T
    split <;> omega
  have l9 : T (832 + 1458 * t) = 416 + 729 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (T (T (T (T (T (T (583 + 1024 * t)))))))))) = 416 + 729 * t
  rw [l0, l1, l2, l3, l4, l5, l6, l7, l8, l9]

def c31 : Chart := ⟨615,1024,519,864,10,5⟩

theorem c31_valid : Valid c31 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (615 + 1024 * t) = 923 + 1536 * t := by
    unfold T
    split <;> omega
  have l1 : T (923 + 1536 * t) = 1385 + 2304 * t := by
    unfold T
    split <;> omega
  have l2 : T (1385 + 2304 * t) = 2078 + 3456 * t := by
    unfold T
    split <;> omega
  have l3 : T (2078 + 3456 * t) = 1039 + 1728 * t := by
    unfold T
    split <;> omega
  have l4 : T (1039 + 1728 * t) = 1559 + 2592 * t := by
    unfold T
    split <;> omega
  have l5 : T (1559 + 2592 * t) = 2339 + 3888 * t := by
    unfold T
    split <;> omega
  have l6 : T (2339 + 3888 * t) = 3509 + 5832 * t := by
    unfold T
    split <;> omega
  have l7 : T (3509 + 5832 * t) = 5264 + 8748 * t := by
    unfold T
    split <;> omega
  have l8 : T (5264 + 8748 * t) = 2632 + 4374 * t := by
    unfold T
    split <;> omega
  have l9 : T (2632 + 4374 * t) = 1316 + 2187 * t := by
    unfold T
    split <;> omega
  have r0 : T (519 + 864 * t) = 779 + 1296 * t := by
    unfold T
    split <;> omega
  have r1 : T (779 + 1296 * t) = 1169 + 1944 * t := by
    unfold T
    split <;> omega
  have r2 : T (1169 + 1944 * t) = 1754 + 2916 * t := by
    unfold T
    split <;> omega
  have r3 : T (1754 + 2916 * t) = 877 + 1458 * t := by
    unfold T
    split <;> omega
  have r4 : T (877 + 1458 * t) = 1316 + 2187 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (T (T (T (T (T (T (615 + 1024 * t)))))))))) = T (T (T (T (T (519 + 864 * t)))))
  rw [l0, l1, l2, l3, l4, l5, l6, l7, l8, l9, r0, r1, r2, r3, r4]

def c32 : Chart := ⟨815,1024,581,729,10,0⟩

theorem c32_valid : Valid c32 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (815 + 1024 * t) = 1223 + 1536 * t := by
    unfold T
    split <;> omega
  have l1 : T (1223 + 1536 * t) = 1835 + 2304 * t := by
    unfold T
    split <;> omega
  have l2 : T (1835 + 2304 * t) = 2753 + 3456 * t := by
    unfold T
    split <;> omega
  have l3 : T (2753 + 3456 * t) = 4130 + 5184 * t := by
    unfold T
    split <;> omega
  have l4 : T (4130 + 5184 * t) = 2065 + 2592 * t := by
    unfold T
    split <;> omega
  have l5 : T (2065 + 2592 * t) = 3098 + 3888 * t := by
    unfold T
    split <;> omega
  have l6 : T (3098 + 3888 * t) = 1549 + 1944 * t := by
    unfold T
    split <;> omega
  have l7 : T (1549 + 1944 * t) = 2324 + 2916 * t := by
    unfold T
    split <;> omega
  have l8 : T (2324 + 2916 * t) = 1162 + 1458 * t := by
    unfold T
    split <;> omega
  have l9 : T (1162 + 1458 * t) = 581 + 729 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (T (T (T (T (T (T (815 + 1024 * t)))))))))) = 581 + 729 * t
  rw [l0, l1, l2, l3, l4, l5, l6, l7, l8, l9]

def c33 : Chart := ⟨1275,1296,1007,1024,4,10⟩

theorem c33_valid : Valid c33 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (1275 + 1296 * t) = 1913 + 1944 * t := by
    unfold T
    split <;> omega
  have l1 : T (1913 + 1944 * t) = 2870 + 2916 * t := by
    unfold T
    split <;> omega
  have l2 : T (2870 + 2916 * t) = 1435 + 1458 * t := by
    unfold T
    split <;> omega
  have l3 : T (1435 + 1458 * t) = 2153 + 2187 * t := by
    unfold T
    split <;> omega
  have r0 : T (1007 + 1024 * t) = 1511 + 1536 * t := by
    unfold T
    split <;> omega
  have r1 : T (1511 + 1536 * t) = 2267 + 2304 * t := by
    unfold T
    split <;> omega
  have r2 : T (2267 + 2304 * t) = 3401 + 3456 * t := by
    unfold T
    split <;> omega
  have r3 : T (3401 + 3456 * t) = 5102 + 5184 * t := by
    unfold T
    split <;> omega
  have r4 : T (5102 + 5184 * t) = 2551 + 2592 * t := by
    unfold T
    split <;> omega
  have r5 : T (2551 + 2592 * t) = 3827 + 3888 * t := by
    unfold T
    split <;> omega
  have r6 : T (3827 + 3888 * t) = 5741 + 5832 * t := by
    unfold T
    split <;> omega
  have r7 : T (5741 + 5832 * t) = 8612 + 8748 * t := by
    unfold T
    split <;> omega
  have r8 : T (8612 + 8748 * t) = 4306 + 4374 * t := by
    unfold T
    split <;> omega
  have r9 : T (4306 + 4374 * t) = 2153 + 2187 * t := by
    unfold T
    split <;> omega
  change T (T (T (T (1275 + 1296 * t)))) = T (T (T (T (T (T (T (T (T (T (1007 + 1024 * t))))))))))
  rw [l0, l1, l2, l3, r0, r1, r2, r3, r4, r5, r6, r7, r8, r9]

def c34 : Chart := ⟨273,1458,191,1024,1,10⟩

theorem c34_valid : Valid c34 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (273 + 1458 * t) = 410 + 2187 * t := by
    unfold T
    split <;> omega
  have r0 : T (191 + 1024 * t) = 287 + 1536 * t := by
    unfold T
    split <;> omega
  have r1 : T (287 + 1536 * t) = 431 + 2304 * t := by
    unfold T
    split <;> omega
  have r2 : T (431 + 2304 * t) = 647 + 3456 * t := by
    unfold T
    split <;> omega
  have r3 : T (647 + 3456 * t) = 971 + 5184 * t := by
    unfold T
    split <;> omega
  have r4 : T (971 + 5184 * t) = 1457 + 7776 * t := by
    unfold T
    split <;> omega
  have r5 : T (1457 + 7776 * t) = 2186 + 11664 * t := by
    unfold T
    split <;> omega
  have r6 : T (2186 + 11664 * t) = 1093 + 5832 * t := by
    unfold T
    split <;> omega
  have r7 : T (1093 + 5832 * t) = 1640 + 8748 * t := by
    unfold T
    split <;> omega
  have r8 : T (1640 + 8748 * t) = 820 + 4374 * t := by
    unfold T
    split <;> omega
  have r9 : T (820 + 4374 * t) = 410 + 2187 * t := by
    unfold T
    split <;> omega
  change T (273 + 1458 * t) = T (T (T (T (T (T (T (T (T (T (191 + 1024 * t))))))))))
  rw [l0, r0, r1, r2, r3, r4, r5, r6, r7, r8, r9]

def c35 : Chart := ⟨1321,1458,927,1024,1,10⟩

theorem c35_valid : Valid c35 := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have l0 : T (1321 + 1458 * t) = 1982 + 2187 * t := by
    unfold T
    split <;> omega
  have r0 : T (927 + 1024 * t) = 1391 + 1536 * t := by
    unfold T
    split <;> omega
  have r1 : T (1391 + 1536 * t) = 2087 + 2304 * t := by
    unfold T
    split <;> omega
  have r2 : T (2087 + 2304 * t) = 3131 + 3456 * t := by
    unfold T
    split <;> omega
  have r3 : T (3131 + 3456 * t) = 4697 + 5184 * t := by
    unfold T
    split <;> omega
  have r4 : T (4697 + 5184 * t) = 7046 + 7776 * t := by
    unfold T
    split <;> omega
  have r5 : T (7046 + 7776 * t) = 3523 + 3888 * t := by
    unfold T
    split <;> omega
  have r6 : T (3523 + 3888 * t) = 5285 + 5832 * t := by
    unfold T
    split <;> omega
  have r7 : T (5285 + 5832 * t) = 7928 + 8748 * t := by
    unfold T
    split <;> omega
  have r8 : T (7928 + 8748 * t) = 3964 + 4374 * t := by
    unfold T
    split <;> omega
  have r9 : T (3964 + 4374 * t) = 1982 + 2187 * t := by
    unfold T
    split <;> omega
  change T (1321 + 1458 * t) = T (T (T (T (T (T (T (T (T (T (927 + 1024 * t))))))))))
  rw [l0, r0, r1, r2, r3, r4, r5, r6, r7, r8, r9]

def atlas10 : List Chart := [c00, c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12, c13, c14, c15, c16, c17, c18, c19, c20, c21, c22, c23, c24, c25, c26, c27, c28, c29, c30, c31, c32, c33, c34, c35]

theorem atlas10_valid : ∀ c ∈ atlas10, Valid c := by
  intro c hc
  simp only [atlas10, List.mem_cons, List.not_mem_nil, or_false] at hc
  rcases hc with h0 | h1 | h2 | h3 | h4 | h5 | h6 | h7 | h8 | h9 | h10 | h11 | h12 | h13 | h14 | h15 | h16 | h17 | h18 | h19 | h20 | h21 | h22 | h23 | h24 | h25 | h26 | h27 | h28 | h29 | h30 | h31 | h32 | h33 | h34 | h35
  · rw [h0]
    exact c00_valid
  · rw [h1]
    exact c01_valid
  · rw [h2]
    exact c02_valid
  · rw [h3]
    exact c03_valid
  · rw [h4]
    exact c04_valid
  · rw [h5]
    exact c05_valid
  · rw [h6]
    exact c06_valid
  · rw [h7]
    exact c07_valid
  · rw [h8]
    exact c08_valid
  · rw [h9]
    exact c09_valid
  · rw [h10]
    exact c10_valid
  · rw [h11]
    exact c11_valid
  · rw [h12]
    exact c12_valid
  · rw [h13]
    exact c13_valid
  · rw [h14]
    exact c14_valid
  · rw [h15]
    exact c15_valid
  · rw [h16]
    exact c16_valid
  · rw [h17]
    exact c17_valid
  · rw [h18]
    exact c18_valid
  · rw [h19]
    exact c19_valid
  · rw [h20]
    exact c20_valid
  · rw [h21]
    exact c21_valid
  · rw [h22]
    exact c22_valid
  · rw [h23]
    exact c23_valid
  · rw [h24]
    exact c24_valid
  · rw [h25]
    exact c25_valid
  · rw [h26]
    exact c26_valid
  · rw [h27]
    exact c27_valid
  · rw [h28]
    exact c28_valid
  · rw [h29]
    exact c29_valid
  · rw [h30]
    exact c30_valid
  · rw [h31]
    exact c31_valid
  · rw [h32]
    exact c32_valid
  · rw [h33]
    exact c33_valid
  · rw [h34]
    exact c34_valid
  · rw [h35]
    exact c35_valid

theorem atlas10_reduction :
    (∀ n, 0<n → Term n) ↔ (∀ n, 0<n → ¬ Covered atlas10 n → Term n) :=
  atlas_reduction atlas10 atlas10_valid

#print axioms chart_sound
#print axioms atlas_reduction
#print axioms c00_valid
#print axioms c01_valid
#print axioms c02_valid
#print axioms c03_valid
#print axioms c04_valid
#print axioms c05_valid
#print axioms c06_valid
#print axioms c07_valid
#print axioms c08_valid
#print axioms c09_valid
#print axioms c10_valid
#print axioms c11_valid
#print axioms c12_valid
#print axioms c13_valid
#print axioms c14_valid
#print axioms c15_valid
#print axioms c16_valid
#print axioms c17_valid
#print axioms c18_valid
#print axioms c19_valid
#print axioms c20_valid
#print axioms c21_valid
#print axioms c22_valid
#print axioms c23_valid
#print axioms c24_valid
#print axioms c25_valid
#print axioms c26_valid
#print axioms c27_valid
#print axioms c28_valid
#print axioms c29_valid
#print axioms c30_valid
#print axioms c31_valid
#print axioms c32_valid
#print axioms c33_valid
#print axioms c34_valid
#print axioms c35_valid
#print axioms atlas10_valid
#print axioms atlas10_reduction

end PP0008Geometry
