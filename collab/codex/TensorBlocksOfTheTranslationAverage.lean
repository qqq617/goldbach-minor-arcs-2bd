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


theorem translationFourierPhase (x y v z a b : ℝ)
    (hv : v ≠ 0) (ex : z=1+v*x) (ey : z*y=x) (hz : z ≠ 0) :
    a*x-b*y=(a*z+b/z-a-b)/v := by
  apply (eq_div_iff hv).2
  field_simp
  linear_combination -a*z*ex+b*ex-b*v*ey

theorem translationReciprocal (x v i j p : ℤ)
    (ex : i*x=1+p*j) :
    (i+v)*x=1+v*x+p*j := by linear_combination ex

theorem translationFourierIndex (a b v : ℤ) :
    a+v-b=0 ↔ b=a+v := by omega

theorem translationCRTPhase (a b d e t u v : ℤ)
    (h : e*u+d*v=1+d*e*t) :
    (a-b)*e*u+(a-b)*d*v-(a-b)=d*e*((a-b)*t) := by
  linear_combination (a-b)*h

theorem translationLocalNorm (p : ℝ) (hp : 0 < p) :
    p*(2/Real.sqrt p)^2=4 := by
  rw [div_pow, Real.sq_sqrt hp.le]
  field_simp
  ring

theorem translationWeightBound (a b W p : ℝ)
    (hp : 0 < p) (h : 1/p ≤ W) (ha : a ≤ 1/p)
    (hb : b ≤ (4/p)*(p*W)) :
    a+b ≤ 5*W := by
  have e : (4/p)*(p*W)=4*W := by field_simp
  linarith

theorem translationOffBound (x y W : ℝ) (hx : |x| ≤ 5*W)
    (hy : |y| ≤ W) : |x-y| ≤ 6*W := by
  have := abs_sub x y
  linarith

theorem translationLabelDifference (p i j t : ℤ)
    (hp : 0 < p) (he : i-j=p*t) (h : |i-j|<p) : i=j := by
  rw [he,abs_mul,abs_of_pos hp] at h
  have ht : |t| < 1 := by
    by_contra! hm
    nlinarith
  rw [abs_lt] at ht
  have hz : t=0 := by omega
  rw [hz] at he
  omega

end GoldbachCollab.MajorBridge
end
