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


theorem lineFactorDeterminant (a b c d x y z w : ℤ) :
    (a*x+b*y)*(c*z+d*w)-(c*x+d*y)*(a*z+b*w)
       =(a*d-b*c)*(x*w-y*z) := by ring

theorem lineFactorIndex (a b c d : ℤ) (p : ℤ) (h : a*d-b*c=p)
    (x y : ℤ) : d*(a*x+b*y)-b*(c*x+d*y) = p*x ∧
      a*(c*x+d*y)-c*(a*x+b*y) = p*y := by
  constructor
  · linear_combination x*h
  · linear_combination y*h

theorem lineFactorScale (j q d t : ℝ) (hd : 0<d) :
    j*((t/Real.sqrt d)^2+(q/d)^2)
      = j/d*(t^2+q^2/d) := by
  rw [div_pow, Real.sq_sqrt hd.le]
  field_simp

theorem lineFactorStep (p m : ℝ) (hp : 2 ≤ p) (hm : 0 ≤ m) :
    (p+1)*m/p ≤ 3/2*m := by
  rw [div_le_iff₀ (by linarith : 0 < p)]
  nlinarith

theorem lineFactorContract (q t b d e : ℝ)
    (hb : 1 ≤ b) (hd : 1 ≤ d) (he : 1 ≤ e) :
    (t/(d*e))^2+q^2/(b*d) ≤ (t^2+q^2)/d := by
  have h₁ : d ≤ (d*e)^2 := by
    have h₂ : d ≤ d*e := by nlinarith
    nlinarith
  rw [add_div,div_pow]
  exact add_le_add (div_le_div_of_nonneg_left (sq_nonneg _) (by linarith) h₁)
    (div_le_div_of_nonneg_left (sq_nonneg _) (by linarith) (by nlinarith))

theorem lineFactorTwice (x y : ℝ) : 2*x*y ≤ x^2+y^2 := by
  nlinarith [sq_nonneg (x-y)]

theorem lineFactorWitness (n d m a b : ℤ) (h : n=d*m)
    (k : m=a*b) : n=d*a*b := by rw [h,k]; ring

theorem lineFactorCount (n k a b : ℝ) (h : a ≤ n) (hk : 0 ≤ k)
    (hb : b ≤ k*a) : b ≤ k*n := hb.trans (mul_le_mul_of_nonneg_left h hk)

end GoldbachCollab.MajorBridge
end
