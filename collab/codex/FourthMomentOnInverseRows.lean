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


theorem inverseRowsFourthScale (N S H : ℝ) (hn : N ≠ 0) (hs : S ≠ 0) :
    (N^2*S)^3*((N*S)^2*(S*H)^2)/(N^2*S^2)^4=H^2/S := by field_simp

theorem inverseRowsCollision (a b c d s t : ℤ) :
    (a*t+c*s)-(b*t+d*s)=(a-b)*t+(c-d)*s := by ring

theorem inverseRowsFactor (r s t u v k l : ℤ)
    (hs : s*u=1+r*k) (ht : t*v=1+r*l) :
    s*t*(u*v)=1+r*(k+l+r*k*l) := by
  rw [show s*t*(u*v)=s*u*(t*v) by ring,hs,ht]
  ring

theorem inverseRowsFourthId (x y z w : ℝ) :
    let a := x+y+z+w
    let b := x^2+y^2+z^2+w^2
    let c := x^3+y^3+z^3+w^3
    let d := x^4+y^4+z^4+w^4
    a^4-6*a^2*b+3*b^2+8*a*c-6*d = 24*x*y*z*w := by
  dsimp
  ring

theorem inverseRowsRepeatedBound (t b : ℝ) :
    10*t^2*b+13*b^2 ≤ t^4/2+63*b^2 := by
  nlinarith [sq_nonneg (t^2-10*b)]

theorem inverseRowsCubic (t b c : ℝ) (h : c^2 ≤ b^3) (hb : 0 ≤ b) :
    2*(t*c) ≤ t^2*b+b^2 := by
  rcases hb.eq_or_lt with he|hp
  · subst b
    norm_num at h ⊢
    have hz : c=0 := by nlinarith [sq_nonneg c]
    rw [hz]
    norm_num
  · apply le_of_mul_le_mul_right _ hp
    nlinarith [sq_nonneg (t*b-c)]

theorem inverseRowsPairCost (N S H F : ℝ)
    (hn : N ≠ 0) (hs : S ≠ 0) (hh : H ≠ 0) (hf : F ≠ 0) :
    N*(N/F)*S*(S^3*H^2+S^2*H^4)/((N*S)^2*(S*H)^2)=
        (1+H^2/S)/F := by field_simp

theorem inverseRowsSaving (f h s : ℝ) (hf : 2734/100000 ≤ f)
    (hh : 2*h-s ≤ 5285/1000000) :
    2*h-s-f ≤ -(22055/1000000) := by linarith

theorem inverseRowsRequired (h s : ℝ) (hh : 2*h-s ≤ 5285/1000000) :
    (2*h-s-54/10000)/4 ≤ -(2875/100000000) := by linarith

end GoldbachCollab.MajorBridge
end
