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

theorem slopeAtIndex (d n c b A g : ℤ) (h : d * (c*b) - c*n = A*g) :
    c*(d*b-n) = A*g := by
  linear_combination h

theorem slopeLineGap (N V A R C B : ℝ) (hn : 0 < N) (hv : 0 < V)
    (hc : 0 < C) (hr : C ≤ R) (hb : 1 ≤ B) (ha : A ≤ C*(N*B*V+N*V)) :
    A ≤ 2*R*N*B*V := by
  have h : N*V ≤ N*B*V := by
    nlinarith [mul_nonneg (show 0 ≤ N*V by positivity) (sub_nonneg.mpr hb)]
  have h' := mul_le_mul_of_nonneg_left h (le_of_lt hc)
  have h'' := mul_le_mul_of_nonneg_right hr (show 0 ≤ N*B*V by positivity)
  nlinarith

theorem slopePointBudget (S H V : ℝ) (h : H*V=S) :
    (S+H*V)^2 = 4*S^2 := by rw [h]; ring

theorem slopeCellCount (N V R A : ℝ) (hn : 0 < N) (ha : 0 < A)
    (hv : 0 < V) (hr : N ≤ R) :
    1 + (N*R*V/A)*(1+R/N) ≤ 1+2*R^2*V/A := by
  have hr' := lt_of_lt_of_le hn hr
  field_simp
  nlinarith [mul_le_mul_of_nonneg_right hr (show 0 ≤ R*V by positivity)]

theorem slopeDualWeight (F S H : ℝ) (hs : 0 < S) (hf : 0 < F) :
    F/S * ((1+S/F)*S^2+S^2*H^2) =
      F*S + S^2 + F*S*H^2 := by
  field_simp

theorem slopeDualExponents (s f h : ℝ)
    (hs : 0.29989 ≤ s ∧ s ≤ 0.300185)
    (hf : 0.02734 ≤ f ∧ f ≤ 0.027835)
    (hh : 0.15224 ≤ h ∧ h ≤ 0.152735) :
    2*s ≤ 0.60037 ∧ f+s+2*h ≤ 0.63349 ∧
    2*s+2*h-2*(s-f) ≤ 0.36114 ∧ 3*s ≥ 0.89967 := by
  rcases hs with ⟨_,_⟩
  rcases hf with ⟨_,_⟩
  rcases hh with ⟨_,_⟩
  repeat' first | apply And.intro | linarith

theorem slopeReplacingBothWeights {E E' T T' U W : ℝ}
    (he : E + E' = 0) (hu : |T-E| ≤ U) (hw : |T'-E'| ≤ W) :
    |T+T'| ≤ U+W := by
  rw [abs_le] at hu hw ⊢
  constructor <;> linarith

end GoldbachCollab.MajorBridge
end
