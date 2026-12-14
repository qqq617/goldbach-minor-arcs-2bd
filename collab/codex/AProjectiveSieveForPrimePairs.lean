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


theorem pairedScaleLength (S H C : ℝ)
    (hs : 0 < S) (hh : 0 < H) (hc : 0 < C)
    (hlo : S*H ≤ C) (hhi : C ≤ S^2) :
    S*H ≤ S^3*H/C ∧ S^3*H/C ≤ S^2 := by
  constructor
  · apply (le_div_iff₀ hc).2
    nlinarith [mul_le_mul_of_nonneg_left hhi (mul_pos hs hh).le]
  · apply (div_le_iff₀ hc).2
    nlinarith [mul_le_mul_of_nonneg_left hlo (sq_nonneg S)]

theorem pairedScaleEqual (M D V R : ℝ) (hd : 0 < D)
    (e : M*D*V=R^2) : M/D*(D^2*V+R^2)=M^2*V+R^2 := by
  apply (div_mul_eq_mul_div _ _ _).trans
  apply (div_eq_iff hd.ne').2
  linear_combination (D-M)*e

theorem pairedScaleFirst (M S H V : ℝ) (hs : 0 < S) :
    (M/S)^2*V*S^2*H^2=M^2*V*H^2 := by field_simp

theorem pairedScaleLine (M S H V : ℝ)
    (hs : 0 < S) (hh : 0 < H) (hv : 0 < V) (hlo : S*H ≤ M) :
    V*S^2*H^4 ≤ M^2*V*H^2 := by
  have h1 : (S*H)^2 ≤ M^2 := by
    have h2 := mul_pos hs hh
    nlinarith
  nlinarith [mul_le_mul_of_nonneg_right h1 (show 0 ≤ V*H^2 by positivity)]

theorem pairedTwoMatrices (x y : ℝ) : 2*x*y ≤ x^2+y^2 := by
  nlinarith [sq_nonneg (x-y)]

theorem pairedErrorSplit (a b c d : ℝ) :
    (a-b)*(c-d)=a*c-b*c-a*d+b*d := by ring

theorem pairedAbsorb (x y z t : ℝ) (ht' : t ≤ 1/2)
    (hy : 0 ≤ y) (h1 : y ≤ t*y+z) (h2 : x ≤ t*y+z) :
    x ≤ 2*z ∧ y ≤ 2*z := by
  constructor <;> nlinarith

theorem pairedColors (x y z : ℝ) (e : 4*x=y) (h : x^2 ≤ z) :
    y^2 ≤ 16*z := by rw [← e]; nlinarith

end GoldbachCollab.MajorBridge
end
