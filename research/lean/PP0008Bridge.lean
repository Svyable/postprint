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

/-- Reaching 1 under the shortcut map is the unrestricted termination goal. -/
def Term (n : Nat) : Prop := ∃ k : Nat, run k n = 1

theorem term_step (n : Nat) (h : Term n) : Term (T n) := by
  obtain ⟨k, hk⟩ := h
  cases k with
  | zero =>
    change n = 1 at hk
    subst n
    exact ⟨1, by decide⟩
  | succ k =>
    exact ⟨k, hk⟩

theorem term_run (k n : Nat) (h : Term n) : Term (run k n) := by
  induction k generalizing n with
  | zero => exact h
  | succ k ih =>
    change Term (run k (T n))
    exact ih (T n) (term_step n h)

theorem term_of_run (k n : Nat) (h : Term (run k n)) : Term n := by
  obtain ⟨j, hj⟩ := h
  exact ⟨k + j, by rw [run_add, hj]⟩

theorem term_of_meeting (n m a b : Nat)
    (heq : run a n = run b m) (hm : Term m) : Term n := by
  apply term_of_run a n
  rw [heq]
  exact term_run b m hm

theorem even_smaller_meeting (m : Nat) (hm : 0 < m) :
    SmallerMeeting (2 * m) := by
  have he : T (2 * m) = m := by
    unfold T
    split <;> omega
  exact ⟨m, 1, 0, hm, by omega, he⟩

theorem inverse_smaller_meeting (m : Nat) :
    SmallerMeeting (3 * m + 2) := by
  have he : T (2 * m + 1) = 3 * m + 2 := by
    unfold T
    split <;> omega
  exact ⟨2 * m + 1, 0, 1, by omega, by omega, he.symm⟩

theorem cylinder_suffix (q : Nat) :
    run 12 (2 * (2048 * q + 1756) + 1) = run 11 (2048 * q + 1756) := by
  have hs : T (2 * (2048 * q + 1756) + 1) =
      3 * (2048 * q + 1757) - 1 := by
    unfold T
    split <;> omega
  have hy : 2048 * q + 1757 - 1 = 2048 * q + 1756 := by omega
  change run 11 (T (2 * (2048 * q + 1756) + 1)) = _
  rw [hs]
  simpa only [hy] using cylinder_1757 q

theorem cylinder_smaller_meeting (k m q : Nat) (hp : 0 < m)
    (h : OddPrefix k m) (hm : run k m = 2048 * q + 1756) :
    SmallerMeeting (2 * m + 1) := by
  have he : run (k + 12) (2 * m + 1) = run (k + 11) m := by
    simp only [run_add, odd_transport k m h, hm]
    exact cylinder_suffix q
  exact ⟨m, k + 12, k + 11, hp, by omega, he⟩

/-- The formally discharged set: even origins, inverse odd predecessors,
    arbitrary-climb coalescence and the explicit bridge cylinder.
    This intentionally does not claim to encode the full Python certificate list. -/
def KnownBridge (n : Nat) : Prop :=
  (∃ m : Nat, 0 < m ∧ n = 2 * m) ∨
  (∃ m : Nat, n = 3 * m + 2) ∨
  (∃ k m : Nat, 0 < m ∧ n = 2 * m + 1 ∧ OddPrefix k m ∧
    (run k m % 4 = 2 ∨ ∃ q : Nat, run k m = 2048 * q + 1756))

theorem known_bridge_smaller_meeting (n : Nat) (h : KnownBridge n) :
    SmallerMeeting n := by
  rcases h with h | h | h
  · obtain ⟨m, hm, rfl⟩ := h
    exact even_smaller_meeting m hm
  · obtain ⟨m, rfl⟩ := h
    exact inverse_smaller_meeting m
  · obtain ⟨k, m, hm, rfl, hp, hc⟩ := h
    rcases hc with hc | ⟨q, hc⟩
    · exact arbitrary_climb_smaller_meeting k m hm hp hc
    · exact cylinder_smaller_meeting k m q hm hp hc

/-- Exact conditional reduction, with both escape and cycle cases retained.
    No unconditional claim of Collatz termination is made. -/
theorem remaining_frontier_implies_collatz
    (h : ∀ n : Nat, 0 < n → ¬ KnownBridge n → Term n) :
    ∀ n : Nat, 0 < n → Term n := by
  have aux : ∀ bound n : Nat, n < bound → 0 < n → Term n := by
    intro bound
    induction bound with
    | zero =>
      intro n hnb
      omega
    | succ bound ih =>
      intro n hnb hn
      by_cases hc : KnownBridge n
      · obtain ⟨m, a, b, hm, hmn, he⟩ := known_bridge_smaller_meeting n hc
        exact term_of_meeting n m a b he (ih m (by omega) hm)
      · exact h n hn hc
  intro n hn
  exact aux (n + 1) n (by omega) hn

#print axioms odd_transport_step
#print axioms odd_transport
#print axioms local_coalescence
#print axioms arbitrary_climb_bridge
#print axioms arbitrary_climb_smaller_meeting
#print axioms cylinder_1757

#print axioms term_step
#print axioms term_run
#print axioms term_of_run
#print axioms term_of_meeting
#print axioms even_smaller_meeting
#print axioms inverse_smaller_meeting
#print axioms cylinder_suffix
#print axioms cylinder_smaller_meeting
#print axioms known_bridge_smaller_meeting
#print axioms remaining_frontier_implies_collatz

end PP0008
