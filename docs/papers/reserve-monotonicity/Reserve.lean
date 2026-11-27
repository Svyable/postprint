-- PP-0001, v0.1. Lean 4 source; execution not verified.
theorem matched_increment (assets liabilities reserve : Nat)
    (h : liabilities ≤ assets) :
    liabilities + reserve ≤ assets + reserve :=
  Nat.add_le_add_right h reserve

theorem reserve_monotonicity (assets liabilities reserve : Nat)
    (h : liabilities ≤ assets) :
    liabilities ≤ assets + reserve :=
  Nat.le_trans h (Nat.le_add_right assets reserve)
