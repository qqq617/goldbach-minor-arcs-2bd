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


/- Algebra and multiplicity bookkeeping in 438. -/

theorem asecond_weight (X Y U r t z : ℝ)
    (hu : 0 < U) (hr : 0 < r) (ht : 0 < t) :
    z*(r*t)*U*(X/(r*U)+Y/(t*U))=z*(t*X+r*Y) := by
  field_simp

theorem asecond_weight_le (X Y r t z : ℝ)
    (hx : 0 ≤ X) (hy : 0 ≤ Y) (hr : z*r ≤ 1) (ht : z*t ≤ 1) :
    z*(t*X+r*Y) ≤ X+Y := by
  nlinarith [mul_le_mul_of_nonneg_right hr hy, mul_le_mul_of_nonneg_right ht hx]

theorem asecond_dyadic (I T C V a : ℝ) (hc : 0 < C)
    (hv : 0 < V) (hi : 0 < I) :
    I*(1+a*(C*V^2/I)*T/(C*V^2))=I+a*T := by
  field_simp

theorem asecond_transfer (S X Y : ℝ) (hs : 0 < S)
    (hx : 0 ≤ X) (hy : X ≤ Y) :
    X+X*Y/S^3*(X+Y) ≤ X*(1+2*Y^2/S^3) := by
  have hy' : 0 ≤ Y := hx.trans hy
  field_simp
  nlinarith [mul_nonneg (mul_nonneg hx hy') (sub_nonneg.mpr hy)]

theorem asecond_repeat {ι κ : Type*} [DecidableEq κ] (A : Finset ι)
    (B : Finset κ) (f : ι → κ) (w : κ → ℝ) (M : ℝ)
    (h : ∀ i ∈ A, f i ∈ B) (hw : ∀ n ∈ B, 0 ≤ w n)
    (hm : ∀ n ∈ B, ((A.filter (fun i => f i = n)).card : ℝ) ≤ M) :
    ∑ i ∈ A, w (f i) ≤ M * ∑ n ∈ B, w n := by
  calc
    _ = ∑ i ∈ A, ∑ n ∈ B, if f i = n then w n else 0 := by
      apply sum_congr rfl
      intro i hi
      simp [h i hi]
    _ = ∑ n ∈ B, ∑ i ∈ A, if f i = n then w n else 0 := sum_comm
    _ ≤ _ := by
      rw [Finset.mul_sum]
      apply sum_le_sum
      intro n hn
      rw [← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul]
      exact mul_le_mul_of_nonneg_right (hm n hn) (hw n hn)

end GoldbachCollab.MajorBridge
end
