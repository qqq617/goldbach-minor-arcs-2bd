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


theorem sfmi_young (x y : ℝ) : 4*x^3*y ≤ 3*x^4+y^4 := by
  have h : 0≤(x-y)^2*((x+y)^2+2*x^2) := by positivity
  linarith

theorem sfmi_tiny (x y : ℝ) :
    y*x^3 ≤ x^4/128 + 96^3*y^4/4 := by
  linarith [sfmi_young x (96*y)]

theorem sfmi_major (x y : ℝ) (hx : 0≤x) (hy : 0≤y) :
    y*(x+y)^3 ≤ x^4/32 + (96^3+4)*y^4 := by
  have ht : 0≤3*y*(x+y)*(x-y)^2 := by positivity
  linarith [sfmi_tiny x y]

theorem sfmi_pair (p q u v w : ℝ)
    (hp : p ≤ 2*u+w) (hq : q ≤ 2*v+w) :
    p+q ≤ 2*(u+v)+2*w := by linarith

theorem sfmi_absorb (X Y R : ℝ) (hr : 0≤R)
    (hx : X≤(X+Y)/8+R) (hy : Y≤(X+Y)/8+R) :
    X+Y ≤ 3*R := by linarith

theorem sfmi_factor (a b c d : ℝ) :
    (1/a)*(1/b)*(1/c)*(1/d)=1/(a*b*c*d) := by
  simp [div_eq_mul_inv,mul_assoc,mul_comm,mul_left_comm]

theorem sfmi_zero (s h a t v : ℝ) (ha : 1≤a) :
    (t^2*v+(s/a)^4)*(s/a*(h/a))^2 ≤
      (t^2*v+s^4)*(s*h)^2/a^4 := by
  have ha0 : 0<a := by linarith
  have h₁ : s/a*(h/a) = s*h/a^2 := by field_simp
  rw [h₁,div_pow (s*h),← mul_div_assoc,←pow_mul]
  norm_num
  apply div_le_div_of_nonneg_right _ (by positivity)
  apply mul_le_mul_of_nonneg_right _ (sq_nonneg _)
  apply add_le_add (le_refl _)
  rw [div_pow]
  exact div_le_self (by positivity) (one_le_pow₀ ha)

theorem sfmi_modes (s h a : ℝ) (ha : 0<a) : (s/a)/(h/a)=s/h := by
  rw [div_div_div_cancel_right₀ ha.ne']

end GoldbachCollab.MajorBridge
end
