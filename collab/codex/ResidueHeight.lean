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


/- The loss V and the two geometric estimates in 363, 373 and 442. -/

theorem resp_ratio (b₁ b₂ D U Y : ℝ) (h₁ : 1 ≤ b₁) (h₂ : 0 < b₂)
    (hd : b₂ ≤ D) (hu : 0 < U) (hy : 0 < Y) :
    (Y/(b₁*U))/(Y/(b₂*U))/D ≤ 1 := by
  have hb : 0 < b₁ := by linarith
  have hD : 0 < D := by linarith
  field_simp
  nlinarith

theorem resp_local (g d v : ℝ) (hd : 1 ≤ d) (hv : 0 < v)
    (hg : 0 ≤ g) (hle : g ≤ v) :
    g^2/(d*v^2) ≤ 1 := by
  have hd' : 0 < d := by linarith
  field_simp
  nlinarith [mul_nonneg (sub_nonneg.mpr hd) (sq_nonneg v)]

theorem resp_turn (z k : ℝ) (hz : 0 < z) (hk : 0 ≤ k) :
    z * min 1 (k^2/z^2) ≤ k := by
  rcases le_total z k with h | h
  · exact le_trans (mul_le_of_le_one_right hz.le (min_le_left _ _)) h
  · have h' : z * (k^2/z^2) ≤ k := by
      field_simp
      nlinarith
    exact le_trans (mul_le_mul_of_nonneg_left (min_le_right _ _) hz.le) h'

theorem resp_restore (V Z : ℝ) (hv : 0 < V) (hz : 0 < Z) :
    V^2/Z*(V/(Z*(V^2/Z)))=V/Z := by field_simp

theorem resp_all (r t b d : ℝ) (hb : b ≤ d) (hd : 0 ≤ d)
    (hr : r ≤ 6/17) (ht : 2/7 ≤ t) :
    3*r+b/2-1-d-t/2 ≤ -10/119 := by linarith

theorem resp_small (r t b d : ℝ) (hb : b ≤ d) (hd : 0 ≤ d)
    (hr : r ≤ 3525/10000) (ht : 3/10 ≤ t) :
    3*r+b/2-1-d-t/2 ≤ -925/10000 ∧ 2*r-1 ≤ -295/1000 := by
  constructor <;> linarith

theorem resp_eighths (r t b d : ℝ) (hb : b ≤ d) (hd : 0 ≤ d)
    (hr : r ≤ 3/8) (ht : 2/7 ≤ t) :
    3*r+b/2-1-d-t/2 ≤ -1/56 := by linarith

end GoldbachCollab.MajorBridge
end
