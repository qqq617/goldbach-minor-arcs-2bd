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


theorem denominatorQuad (a b c d : ℝ)
    (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0) (hd : d ≠ 0) :
    1/a+1/b-1/c-1/d = ((a+b)*c*d-(c+d)*a*b)/(a*b*c*d) := by
  field_simp
  ring

theorem denominatorClearing (a b c d g h j k : ℝ)
    (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0) (hd : d ≠ 0) :
    g/a+h/b-j/c-k/d = ((g*b+h*a)*c*d-(j*d+k*c)*a*b)/(a*b*c*d) := by
  field_simp
  ring

theorem denominatorIntegerValue (u l g : ℤ) :
    u-(u-l*g)=l*g := by ring

theorem denominatorTwoHighest (e f g h : ℕ)
    (hi : f=e) : 2*e ≤ e+f+g+h := by omega

theorem denominatorLcmCount (p f n s : ℝ)
    (hp : 0 ≤ p) (hf : 0 ≤ f) (hn : p*f=n) (hs : f^2≤s) :
    p^2*f^4*n ≤ n^3*s := by
  rw [← hn]
  nlinarith [mul_le_mul_of_nonneg_left hs (show 0 ≤ (p*f)^3 by positivity)]

theorem denominatorQuadBudget (n s : ℝ) (hn : 0 ≤ n) (hs : n ≤ s) :
    n^4 ≤ n^3*s := by
  nlinarith [mul_le_mul_of_nonneg_left hs (show 0 ≤ n^3 by positivity)]

theorem denominatorFourierScale (c n : ℝ) :
    c*(c*n^2)=(c*n)^2 := by ring

theorem denominatorDistinctWitness (a b c d x y : ℤ)
    (h : a+b-c-d=x*y) (e : a+b=c+d) : x*y=0 := by
  linear_combination -h+e

end GoldbachCollab.MajorBridge
end
