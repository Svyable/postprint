import Lean.Elab.Tactic.Omega

/-!
Independent PP-0008 research proof candidates.
No Mathlib dependency. Build and axiom audit required before certification.
-/
set_option warningAsError true

namespace PP0008

def T (n : Nat) : Nat :=
  if n % 2 = 0 then n / 2 else (3 * n + 1) / 2

def run : Nat → Nat → Nat
  | 0, n => n
  | k + 1, n => run k (T n)

def OddPrefix : Nat → Nat → Prop
  | 0, _ => True
  | k + 1, n => n % 2 = 1 ∧ OddPrefix k (T n)

theorem run_add (a b n : Nat) :
    run (a + b) n = run b (run a n) := by
  induction a generalizing n with
  | zero => simp only [Nat.zero_add, run]
  | succ a ih =>
    simpa only [Nat.succ_add, run] using ih (T n)

theorem odd_transport_step (m : Nat) (h : m % 2 = 1) :
    T (2 * m + 1) = 2 * T m + 1 := by
  have h1 : (2 * m + 1) % 2 ≠ 0 := by omega
  have h2 : m % 2 ≠ 0 := by omega
  simp only [T, if_neg h1, if_neg h2]
  omega

theorem odd_transport (k m : Nat) (h : OddPrefix k m) :
    run k (2 * m + 1) = 2 * run k m + 1 := by
  induction k generalizing m with
  | zero => rfl
  | succ k ih =>
    change m % 2 = 1 ∧ OddPrefix k (T m) at h
    change run k (T (2 * m + 1)) = 2 * run k (T m) + 1
    rw [odd_transport_step m h.1]
    exact ih (T m) h.2

theorem local_coalescence (q : Nat) :
    run 3 (8 * q + 5) = run 2 (4 * q + 2) := by
  have h1 : T (8 * q + 5) = 12 * q + 8 := by
    unfold T
    split <;> omega
  have h2 : T (12 * q + 8) = 6 * q + 4 := by
    unfold T
    split <;> omega
  have h3 : T (6 * q + 4) = 3 * q + 2 := by
    unfold T
    split <;> omega
  have h4 : T (4 * q + 2) = 2 * q + 1 := by
    unfold T
    split <;> omega
  have h5 : T (2 * q + 1) = 3 * q + 2 := by
    unfold T
    split <;> omega
  change T (T (T (8 * q + 5))) = T (T (4 * q + 2))
  rw [h1, h2, h3, h4, h5]

/-- Parametric arbitrary-climb bridge. OddPrefix concerns the smaller origin. -/
theorem arbitrary_climb_bridge (k m : Nat)
    (h : OddPrefix k m) (hm : run k m % 4 = 2) :
    run (k + 3) (2 * m + 1) = run (k + 2) m := by
  let q := run k m / 4
  have e : run k m = 4 * q + 2 := by
    dsimp [q]
    omega
  have hx : 2 * run k m + 1 = 8 * q + 5 := by omega
  simp only [run_add, odd_transport k m h]
  rw [hx, e]
  exact local_coalescence q

/-- A meeting with a smaller positive origin. -/
def SmallerMeeting (n : Nat) : Prop :=
  ∃ m a b : Nat, 0 < m ∧ m < n ∧ run a n = run b m

theorem arbitrary_climb_smaller_meeting (k m : Nat)
    (hp : 0 < m) (h : OddPrefix k m) (hm : run k m % 4 = 2) :
    SmallerMeeting (2 * m + 1) := by
  exact ⟨m, k + 3, k + 2, hp, by omega, arbitrary_climb_bridge k m h hm⟩

/-- Explicit infinite 11-step bridge cylinder, all natural lifts. -/
theorem cylinder_1757 (q : Nat) :
    run 11 (3 * (2048 * q + 1757) - 1) =
    run 11 (2048 * q + 1757 - 1) := by
  have x0 : 3 * (2048 * q + 1757) - 1 = 6144 * q + 5270 := by omega
  have y0 : 2048 * q + 1757 - 1 = 2048 * q + 1756 := by omega
  have p0 : T (6144 * q + 5270) = 3072 * q + 2635 := by
    unfold T
    split <;> omega
  have p1 : T (3072 * q + 2635) = 4608 * q + 3953 := by
    unfold T
    split <;> omega
  have p2 : T (4608 * q + 3953) = 6912 * q + 5930 := by
    unfold T
    split <;> omega
  have p3 : T (6912 * q + 5930) = 3456 * q + 2965 := by
    unfold T
    split <;> omega
  have p4 : T (3456 * q + 2965) = 5184 * q + 4448 := by
    unfold T
    split <;> omega
  have p5 : T (5184 * q + 4448) = 2592 * q + 2224 := by
    unfold T
    split <;> omega
  have p6 : T (2592 * q + 2224) = 1296 * q + 1112 := by
    unfold T
    split <;> omega
  have p7 : T (1296 * q + 1112) = 648 * q + 556 := by
    unfold T
    split <;> omega
  have p8 : T (648 * q + 556) = 324 * q + 278 := by
    unfold T
    split <;> omega
  have p9 : T (324 * q + 278) = 162 * q + 139 := by
    unfold T
    split <;> omega
  have p10 : T (162 * q + 139) = 243 * q + 209 := by
    unfold T
    split <;> omega
  have s0 : T (2048 * q + 1756) = 1024 * q + 878 := by
    unfold T
    split <;> omega
  have s1 : T (1024 * q + 878) = 512 * q + 439 := by
    unfold T
    split <;> omega
  have s2 : T (512 * q + 439) = 768 * q + 659 := by
    unfold T
    split <;> omega
  have s3 : T (768 * q + 659) = 1152 * q + 989 := by
    unfold T
    split <;> omega
  have s4 : T (1152 * q + 989) = 1728 * q + 1484 := by
    unfold T
    split <;> omega
  have s5 : T (1728 * q + 1484) = 864 * q + 742 := by
    unfold T
    split <;> omega
  have s6 : T (864 * q + 742) = 432 * q + 371 := by
    unfold T
    split <;> omega
  have s7 : T (432 * q + 371) = 648 * q + 557 := by
    unfold T
    split <;> omega
  have s8 : T (648 * q + 557) = 972 * q + 836 := by
    unfold T
    split <;> omega
  have s9 : T (972 * q + 836) = 486 * q + 418 := by
    unfold T
    split <;> omega
  have s10 : T (486 * q + 418) = 243 * q + 209 := by
    unfold T
    split <;> omega
  rw [x0, y0]
  change T (T (T (T (T (T (T (T (T (T (T (6144 * q + 5270))))))))))) = T (T (T (T (T (T (T (T (T (T (T (2048 * q + 1756)))))))))))
  rw [p0, p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]

#print axioms odd_transport_step
#print axioms odd_transport
#print axioms local_coalescence
#print axioms arbitrary_climb_bridge
#print axioms arbitrary_climb_smaller_meeting
#print axioms cylinder_1757

end PP0008
