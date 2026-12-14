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


theorem primitiveRowIntegralSlope (c x j : ℤ)
    (hx : x=j*c) (h : ∃ a b : ℤ, a*c+b*x=1) :
    c ∣ 1 := by
  obtain ⟨a,b,he⟩ := h
  refine ⟨a+b*j,?_⟩
  linear_combination -he+b*hx

theorem primitiveRowSeparation (a b s t h : ℤ)
    (he : a*t-b*s=h*s*t) : s ∣ a*t := by
  exact ⟨b+h*t,by linear_combination he⟩

theorem primitiveRowVariance (a H : ℝ) (ha : 0 ≤ a) (hh : 0 ≤ H) :
    |a-H| ≤ a+H := by rw [abs_le]; constructor <;> linarith

theorem primitiveRowMatrix (S H W T : ℝ)
    (hw : 0 ≤ W) (hw' : W ≤ 1)
    (ht : 0 ≤ T) (he : T ≤ S*H + S*H^2*W) :
    T^2 ≤ 2*S^2*H^2+2*S^2*H^4*W := by
  have hk : 0 ≤ W*(1-W) := mul_nonneg hw (by linarith)
  have h₁ : T^2 ≤ (S*H+S*H^2*W)^2 := by nlinarith
  nlinarith [sq_nonneg (S*H-S*H^2*W),
              mul_nonneg (sq_nonneg (S*H^2)) hk]

theorem primitiveRowMainScale (S H V M : ℝ) :
    (S*H)*(M^2*V*H)=M^2*V*S*H^2 := by ring

theorem primitiveRowIntegralScale (S H V : ℝ) :
    (S*H^2)*H^2*V=V*S*H^4 := by ring

theorem primitiveRowPeriod (S H M V : ℝ)
    (hv : 0 < V) (he : H*V=S) (hm : S*H ≤ M) :
    S^2 ≤ M*V := by
  calc
    _ = S*H*V := by linear_combination -S*he
    _ ≤ _ := mul_le_mul_of_nonneg_right hm hv.le

theorem primitiveRowScaling (S H V M : ℝ)
    (hv : 0 < V) (he : H*V=S) (hm : H ≤ M) :
    S ≤ M*V := by
  rw [← he]
  exact mul_le_mul_of_nonneg_right hm hv.le

end GoldbachCollab.MajorBridge
end
