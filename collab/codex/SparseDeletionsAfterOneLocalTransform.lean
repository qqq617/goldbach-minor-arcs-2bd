import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Int.ModEq
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge


theorem oneSidePhase (d e : ℝ) (i j : ℝ)
    (hd : d ≠ 0) (he : e ≠ 0) :
    i/d+j/e=(i*e+j*d)/(d*e) := by field_simp

theorem oneSideWindow (d e P Y i j k : ℝ)
    (hd : 0 < d) (he : 0 < e)
    (h : |i/d+j/e-k| ≤ Y/P) :
    |i*e+j*d-k*(d*e)| ≤ (Y/P)*(d*e) := by
  have e1 : i*e+j*d-k*(d*e)=(i/d+j/e-k)*(d*e) := by
    field_simp
  rw [e1,abs_mul,abs_of_pos (mul_pos hd he)]
  exact mul_le_mul_of_nonneg_right h (mul_pos hd he).le

theorem oneSideTriangle (x y a b : ℝ) (hx : x^2 ≤ a) (hy : y^2 ≤ b) :
    (x+y)^2 ≤ 2*a+2*b := by nlinarith [sq_nonneg (x-y)]

theorem oneSideSparseCost (L W K : ℝ)
    (h : K ≤ L*W) (P : ℝ) (hp : 0 < P) : 5/P*K ≤ 5*L/P*W := by
  calc
    _ ≤ 5/P*(L*W) := mul_le_mul_of_nonneg_left h (by positivity)
    _ = _ := by ring

theorem oneSideLargest (L W y : ℝ) (hl : 0 < L)
    (h : L*y^2 ≤ W) : y^2 ≤ W/L := by
  apply (le_div_iff₀ hl).2
  linarith

theorem oneSideNorm (C N S H P L : ℝ)
    (hn : 0 < N) (hs : 0 < S) (hp : 0 < P)
    (he : C=N*S) :
    (L/P)*(C^2*(S*H)^2)/(C*N*S^4)=(H^2/S)*(L/P) := by
  rw [he]
  field_simp

theorem oneSideMargin (s h q : ℝ)
    (hs : s ≤ 0.300185) (hq : 0.5624 ≤ q) (hh : 2*h-s ≤ 0.005285) :
    2*h-s+0.2567-(q-s) ≤ -0.00023 := by linarith

theorem oneSideSize (z s q : ℝ) (hz : z ≤ 0.29005)
    (hs : s ≤ 0.300185) (hq : 0.5624 ≤ q) :
    z+s-q+0.0001 ≤ 0.027935 ∧ 2*s-q+0.0001 ≤ 0.03807 := by
  constructor <;> linarith

end GoldbachCollab.MajorBridge
end
