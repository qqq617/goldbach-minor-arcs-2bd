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


theorem rowProgressionPhase (a b d A y i : ℤ) :
    (a+(i+b)*d)*A*y=(a+b*d)*A*y+i*(d*A)*y := by ring

theorem rowProgressionTriangular (h j : ℝ) (hj : 0 < j) (hh : 0 ≤ h)
    (hb : h ≤ j) : 0 ≤ (j-h)/j^2 ∧ (j-h)/j^2 ≤ 1/j := by
  constructor
  · exact div_nonneg (by linarith) (by positivity)
  · apply (div_le_div_iff₀ (by positivity) hj).mpr
    nlinarith [mul_nonneg hh (le_of_lt hj)]

theorem rowProgressionBalance (R D x : ℝ) (hr : R ≠ 0) (hd : D ≠ 0) :
    (D/R)*(1+x/D)=(D+x)/R := by field_simp

theorem rowProgressionSum (J N S B t : ℝ)
    (hj : J ≠ 0) (hn : N ≠ 0) :
    t/J+B*(S/N)/J=(t+B*S/N)/J := by field_simp

theorem rowProgressionEndpoint (f : ℝ) (hf : 2734/100000 ≤ f) :
    219/10000-f ≤ -(544/100000) := by linarith

theorem rowProgressionUnion (z s q : ℝ)
    (hz : 28995/100000 ≤ z) (hq : q ≤ 5625/10000) :
    119/10000+s-z-(z+s-q) ≤ -(55/10000) := by linarith

theorem rowProgressionEvenWeight (t a : ℝ) :
    t-(t-a)=a := by ring

theorem rowProgressionHarmonic (L a b : ℝ) (hl : 0 ≤ L) (ha : 0 < a)
    (hb : a ≤ b) : L/b ≤ L/a :=
  div_le_div_of_nonneg_left hl ha hb

theorem rowProgressionWitness (x h j : ℝ)
    (hh : 0 ≤ h) (hc : h*j ≤ 1) (hv : x ≤ j) :
    h*x ≤ 1 := le_trans (mul_le_mul_of_nonneg_left hv hh) hc

end GoldbachCollab.MajorBridge
end
