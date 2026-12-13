import PP0008Bridge

/-! PP-0008: exact affine bridge reduction and inverse rectangle.
Uses the same shortcut map and iteration as PP0008Bridge, not a new model.
-/
set_option warningAsError true

namespace PP0008

def Meeting (x y : Nat) : Prop := ∃ a b : Nat, run a x = run b y

def Bridge (z : Nat) : Prop := Meeting z (6*z+1)

theorem meeting_symm {x y : Nat} (h : Meeting x y) : Meeting y x := by
  obtain ⟨a,b,e⟩ := h
  exact ⟨b,a,e.symm⟩

theorem meeting_trans {x y z : Nat} (h : Meeting x y) (g : Meeting y z) :
    Meeting x z := by
  obtain ⟨a,b,e⟩ := h
  obtain ⟨c,d,f⟩ := g
  refine ⟨a+c,d+b,?_⟩
  calc
    run (a+c) x = run c (run a x) := run_add a c x
    _ = run c (run b y) := by rw [e]
    _ = run (b+c) y := (run_add b c y).symm
    _ = run (c+b) y := by rw [Nat.add_comm b c]
    _ = run b (run c y) := run_add c b y
    _ = run b (run d z) := by rw [f]
    _ = run (d+b) z := (run_add d b z).symm

theorem meeting_iff_of_endpoints {a b c d : Nat}
    (h : Meeting a c) (g : Meeting b d) :
    Meeting a b ↔ Meeting c d := by
  constructor
  · intro e
    exact meeting_trans (meeting_symm h) (meeting_trans e g)
  · intro e
    exact meeting_trans h (meeting_trans e (meeting_symm g))

theorem meeting_of_run_eq {a x y : Nat} (h : run a x = y) : Meeting x y :=
  ⟨a,0,h⟩

theorem term_of_meeting_right {x y : Nat} (h : Meeting x y) (hy : Term y) :
    Term x := by
  obtain ⟨a,b,e⟩ := h
  exact term_of_meeting x y a b e hy

theorem meeting_of_terms {x y : Nat} (hx : Term x) (hy : Term y) :
    Meeting x y := by
  obtain ⟨a,ha⟩ := hx
  obtain ⟨b,hb⟩ := hy
  exact ⟨a,b,ha.trans hb.symm⟩

/-- Every positive number is an odd number times a power of two. -/
theorem odd_times_pow_two (n : Nat) (hn : 0<n) :
    ∃ r u : Nat, u%2=1 ∧ n=u*2^r := by
  have aux : ∀ bound n : Nat, n<bound → 0<n →
      ∃ r u : Nat, u%2=1 ∧ n=u*2^r := by
    intro bound
    induction bound with
    | zero => intro n h _; omega
    | succ bound ih =>
      intro n h hn
      by_cases he : n%2=0
      · obtain ⟨r,u,hu,eq⟩ := ih (n/2) (by omega) (by omega)
        refine ⟨r+1,u,hu,?_⟩
        rw [Nat.pow_succ, ← Nat.mul_assoc, ← eq]
        omega
      · refine ⟨0,n,by omega,?_⟩
        simp
  exact aux (n+1) n (by omega) hn

/-- A finite all-odd prefix followed by an even state, with no termination assumption. -/
theorem odd_prefix_factor (r u : Nat) (hu : u%2=1) :
    OddPrefix r (u*2^r-1) ∧ run r (u*2^r-1)%2=0 := by
  induction r generalizing u with
  | zero =>
    simp only [Nat.pow_zero, Nat.mul_one, OddPrefix, run]
    exact ⟨True.intro, by omega⟩
  | succ r ih =>
    have hp : 0<u*2^r := Nat.mul_pos (by omega) (Nat.pow_pos (by decide))
    have hm : u*2^(r+1) = (u*2^r)*2 := by rw [Nat.pow_succ, ← Nat.mul_assoc]
    have hs : T (u*2^(r+1)-1) = (3*u)*2^r-1 := by
      rw [hm, Nat.mul_assoc 3 u (2^r)]
      unfold T
      split <;> omega
    have hu3 : (3*u)%2=1 := by omega
    obtain ⟨hpre,he⟩ := ih (3*u) hu3
    change ((u*2^(r+1)-1)%2=1 ∧ OddPrefix r (T (u*2^(r+1)-1))) ∧
      run r (T (u*2^(r+1)-1))%2=0
    rw [hs]
    exact ⟨⟨by rw [hm]; omega,hpre⟩,he⟩

theorem exists_odd_prefix_even (n : Nat) :
    ∃ r : Nat, OddPrefix r n ∧ run r n%2=0 := by
  obtain ⟨r,u,hu,eq⟩ := odd_times_pow_two (n+1) (by omega)
  have hn : n=u*2^r-1 := by omega
  refine ⟨r,?_⟩
  rw [hn]
  exact odd_prefix_factor r u hu

theorem odd_prefix_last_mod_three (r n : Nat) (h : OddPrefix (r+1) n) :
    run (r+1) n%3=2 := by
  induction r generalizing n with
  | zero =>
    have hn : n%2=1 := h.1
    change T n%3=2
    unfold T
    split <;> omega
  | succ r ih =>
    change n%2=1 ∧ OddPrefix (r+1) (T n) at h
    change run (r+1) (T n)%3=2
    exact ih (T n) h.2

/-- At the one-halving boundary the two endpoints are exactly a bridge. -/
theorem affine_bridge_boundary (r m z : Nat) (h : OddPrefix r m)
    (he : run r m=4*z) :
    run (r+2) (2*m+1)=6*z+1 ∧ run (r+2) m=z := by
  have h1 : T (8*z+1)=12*z+2 := by unfold T; split <;> omega
  have h2 : T (12*z+2)=6*z+1 := by unfold T; split <;> omega
  have h3 : T (4*z)=2*z := by unfold T; split <;> omega
  have h4 : T (2*z)=z := by unfold T; split <;> omega
  constructor
  · rw [run_add, odd_transport r m h, he]
    have h5 : 2*(4*z)+1=8*z+1 := by omega
    rw [h5]
    change T (T (8*z+1))=6*z+1
    rw [h1,h2]
  · rw [run_add, he]
    change T (T (4*z))=z
    rw [h3,h4]

/-- The prior written bridge equivalence, now using the actual PP0008 definitions. -/
theorem all_bridges_imply_collatz
    (h : ∀ z : Nat, z%3=2 → Bridge z) : ∀ n : Nat, 0<n → Term n := by
  have aux : ∀ bound n : Nat, n<bound → 0<n → Term n := by
    intro bound
    induction bound with
    | zero => intro n hn _; omega
    | succ bound ih =>
      intro n hn hp
      by_cases h1 : n=1
      · exact ⟨0,h1⟩
      by_cases he : n%2=0
      · have e : T n=n/2 := by simp [T,he]
        apply term_of_run 1 n
        change Term (T n)
        rw [e]
        exact ih (n/2) (by omega) (by omega)
      · let m := n/2
        have nm : n=2*m+1 := by dsimp [m]; omega
        have hm : 0<m := by dsimp [m]; omega
        have mt : Term m := ih m (by omega) hm
        by_cases hme : m%2=0
        · have e1 : T (2*m+1)=3*m+2 := by unfold T; split <;> omega
          have e2 : T (3*m+2)=(3*m+2)/2 := by unfold T; split <;> omega
          apply term_of_run 2 n
          rw [nm]
          change Term (T (T (2*m+1)))
          rw [e1,e2]
          exact ih ((3*m+2)/2) (by omega) (by omega)
        · obtain ⟨r,hr,hrEven⟩ := exists_odd_prefix_even m
          by_cases ht : run r m%4=2
          · rw [nm]
            exact term_of_meeting (2*m+1) m (r+3) (r+2)
              (arbitrary_climb_bridge r m hr ht) mt
          · have hmod : run r m%4=0 := by omega
            have hthree : run r m%3=2 := by
              cases r with
              | zero =>
                change m%2=0 at hrEven
                exact False.elim (hme hrEven)
              | succ r => exact odd_prefix_last_mod_three r m hr
            let z := run r m/4
            have hz : run r m=4*z := by dsimp [z]; omega
            have hz3 : z%3=2 := by omega
            obtain ⟨en,em⟩ := affine_bridge_boundary r m z hr hz
            have zt : Term z := by
              rw [← em]
              exact term_run (r+2) m mt
            have yt : Term (6*z+1) := term_of_meeting_right (meeting_symm (h z hz3)) zt
            apply term_of_run (r+2) n
            rw [nm,en]
            exact yt
  intro n hp
  exact aux (n+1) n (by omega) hp

theorem collatz_iff_all_bridges :
    (∀ n : Nat, 0<n → Term n) ↔ (∀ z : Nat, z%3=2 → Bridge z) := by
  constructor
  · intro h z hz
    exact meeting_of_terms (h z (by omega)) (h (6*z+1) (by omega))
  · exact all_bridges_imply_collatz

theorem p_transport (k : Nat) (hk : 0<k) : T (2*k-1)=3*k-1 := by
  unfold T
  split <;> omega

theorem q_transport (k : Nat) (hk : 0<k) : run 3 (48*k-5)=54*k-5 := by
  have h1 : T (48*k-5)=72*k-7 := by unfold T; split <;> omega
  have h2 : T (72*k-7)=108*k-10 := by unfold T; split <;> omega
  have h3 : T (108*k-10)=54*k-5 := by unfold T; split <;> omega
  change T (T (T (48*k-5)))=54*k-5
  rw [h1,h2,h3]

/-- Unit rectangle: the two smaller side bridges make the two opposite
    corner bridges equivalent; no assumption that the corner is admissible. -/
theorem rectangle_iff (k : Nat) (hk : 0<k)
    (ha : Bridge (18*k-1)) (hb : Bridge (24*k-1)) :
    Bridge (27*k-1) ↔ Bridge (16*k-1) := by
  have p1 : Meeting (18*k-1) (27*k-1) :=
    meeting_of_run_eq (a:=1) (by simpa only [run, ← Nat.mul_assoc] using p_transport (9*k) (by omega))
  have p2 : Meeting (16*k-1) (24*k-1) :=
    meeting_of_run_eq (a:=1) (by simpa only [run, ← Nat.mul_assoc] using p_transport (8*k) (by omega))
  have q1 : Meeting (6*(24*k-1)+1) (6*(27*k-1)+1) := by
    apply meeting_of_run_eq (a:=3)
    have a : 6*(24*k-1)+1=48*(3*k)-5 := by omega
    have b : 6*(27*k-1)+1=54*(3*k)-5 := by omega
    rw [a,b]
    exact q_transport (3*k) (by omega)
  have q2 : Meeting (6*(16*k-1)+1) (6*(18*k-1)+1) := by
    apply meeting_of_run_eq (a:=3)
    have a : 6*(16*k-1)+1=48*(2*k)-5 := by omega
    have b : 6*(18*k-1)+1=54*(2*k)-5 := by omega
    rw [a,b]
    exact q_transport (2*k) (by omega)
  have l : Meeting (27*k-1) (6*(16*k-1)+1) :=
    meeting_trans (meeting_symm p1) (meeting_trans ha (meeting_symm q2))
  have r : Meeting (6*(27*k-1)+1) (16*k-1) :=
    meeting_trans (meeting_symm q1) (meeting_trans (meeting_symm hb) (meeting_symm p2))
  constructor
  · intro h
    exact meeting_symm ((meeting_iff_of_endpoints l r).mp h)
  · intro h
    exact (meeting_iff_of_endpoints l r).mpr (meeting_symm h)

/-- A single unit rectangle discharges every z = 80 (mod 81) by strong induction. -/
theorem bridges_of_residual81
    (h : ∀ z : Nat, z%3=2 → z%81≠80 → Bridge z) :
    ∀ z : Nat, z%3=2 → Bridge z := by
  have aux : ∀ bound z : Nat, z<bound → z%3=2 → Bridge z := by
    intro bound
    induction bound with
    | zero => intro z hz _; omega
    | succ bound ih =>
      intro z hz h3
      by_cases hc : z%81=80
      · let k := z/81+1
        have hk : 0<k := by dsimp [k]; omega
        have e : z=81*k-1 := by dsimp [k]; omega
        have ha : Bridge (54*k-1) := ih _ (by omega) (by omega)
        have hb : Bridge (72*k-1) := ih _ (by omega) (by omega)
        have hd : Bridge (48*k-1) := ih _ (by omega) (by omega)
        have hrect : Bridge (81*k-1) ↔ Bridge (48*k-1) := by
          simpa only [← Nat.mul_assoc] using rectangle_iff (3*k) (by omega)
            (by simpa only [← Nat.mul_assoc] using ha)
            (by simpa only [← Nat.mul_assoc] using hb)
        rw [e]
        exact hrect.mpr hd
      · exact h z h3 hc
  intro z h3
  exact aux (z+1) z (by omega) h3

theorem collatz_iff_residual81 :
    (∀ n : Nat, 0<n → Term n) ↔
      (∀ z : Nat, z%3=2 → z%81≠80 → Bridge z) := by
  constructor
  · intro h z hz _
    exact (collatz_iff_all_bridges.mp h) z hz
  · intro h
    exact all_bridges_imply_collatz (bridges_of_residual81 h)

#print axioms meeting_symm
#print axioms meeting_trans
#print axioms meeting_iff_of_endpoints
#print axioms meeting_of_run_eq
#print axioms term_of_meeting_right
#print axioms meeting_of_terms
#print axioms odd_times_pow_two
#print axioms odd_prefix_factor
#print axioms exists_odd_prefix_even
#print axioms odd_prefix_last_mod_three
#print axioms affine_bridge_boundary
#print axioms all_bridges_imply_collatz
#print axioms collatz_iff_all_bridges
#print axioms p_transport
#print axioms q_transport
#print axioms rectangle_iff
#print axioms bridges_of_residual81
#print axioms collatz_iff_residual81
#check collatz_iff_residual81

end PP0008
