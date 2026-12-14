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


theorem jointSampleBudget (N S H : ℝ) (hn : 0<N) (hs : 0<S) :
    ((N*S)^2*Real.sqrt (N*S)*(S*H)*Real.sqrt N/(N*S)/(N^2*S^3))^2
        = H^2/S := by
  simp only [div_pow,mul_pow,Real.sq_sqrt (mul_pos hn hs).le,Real.sq_sqrt hn.le]
  field_simp

theorem jointSamplePhase (a b c t : ℝ)
    (ha : a^2 ≤ 1) (hb : b^2 ≤ t) (hc : c^2 ≤ a*b) : c^4 ≤ t := by
  have e : c^4 ≤ (a*b)^2 := by nlinarith [mul_le_mul_of_nonneg_left hc (sq_nonneg c)]
  have h : (a*b)^2 ≤ b^2 := by nlinarith [mul_le_mul_of_nonneg_left ha (sq_nonneg b)]
  exact le_trans e (h.trans hb)

theorem jointSampleSmall (a b t : ℝ)
    (hi : |a| ≤ t) : |a*b| ≤ t*|b| := by
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_right hi (abs_nonneg _)

theorem jointSampleMass (w x t : ℝ) (hw : 0≤w)
    (ht : t ≤ x^2) : t*w ≤ x^2*w := mul_le_mul_of_nonneg_right ht hw

theorem jointSampleSubsetExponent (h s : ℝ) (hd : 2*h-s ≤ 5285/1000000) :
    h-s/2-108/10000/4 ≤ -115/2000000 := by linarith

theorem jointSampleLevelExponent (h s : ℝ) (hd : 2*h-s ≤ 5285/1000000) :
    h-s/2-27/10000 ≤ -115/2000000 := by linarith

theorem jointSampleRowExponent (z s : ℝ) (hz : z ≥ 28995/100000)
    (hs : s ≥ 29989/100000) :
    2791/10000 ≤ z-108/10000 ∧ 2890/10000 ≤ s-108/10000 := by
  constructor <;> linarith

theorem jointSampleFrequencyExponent (z s : ℝ)
    (hz : z ≥ 28995/100000) (hs : s ≥ 29989/100000) :
    579/1000 ≤ z+s-108/10000 := by linarith

end GoldbachCollab.MajorBridge
end
