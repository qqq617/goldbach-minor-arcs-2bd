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

/-- The displacement of the rounded inverse after lifting the inverse relation. -/
theorem rpf_lift (v r p t k L a b : ℤ) (hb : v*r*t = k+p*b) :
    p*(v*r*a-L*b)-k*L = v*r*(p*a-L*t) := by
  linear_combination L * hb

theorem rpf_progression (v r p t k L a b : ℤ) (hb : v*r*t = k+p*b) :
    v*r ∣ p*(v*r*a-L*b)-k*L := ⟨_, rpf_lift v r p t k L a b hb⟩

theorem rpf_reduction (z v r p t k L g : ℤ)
    (hp : p*z-k*L = v*r*t) (hz : g ∣ z) (hr : g ∣ r) :
    g ∣ k*L := by
  have hu : g ∣ p*z := dvd_mul_of_dvd_right hz p
  have hv : g ∣ p*z-k*L := hp ▸ dvd_mul_of_dvd_left (dvd_mul_of_dvd_right hr v) t
  simpa using dvd_sub hu hv

theorem rpf_cross (v L r s t w a b c d x y z h : ℤ)
    (had : L ∣ a*b-c*d) :
    L ∣ (v*r*a-L*x)*(v*s*b-L*y)*t*w -
           (v*t*c-L*z)*(v*w*d-L*h)*r*s := by
  obtain ⟨k,hk⟩ := had
  refine ⟨v^2*r*s*t*w*k - v*r*a*y*t*w - v*s*b*x*t*w + L*x*y*t*w
           + v*t*c*h*r*s + v*w*d*z*r*s - L*z*h*r*s, ?_⟩
  linear_combination v^2*r*s*t*w * hk

theorem rpf_angle (x y u v X Y L : ℝ) (h : L ≤ x*v-u*y)
    (hp : 0 < X) (hq : 0 < Y) :
    L / (X*Y) ≤ x/X*(v/Y)-u/X*(y/Y) := by
  rw [div_mul_div_comm, div_mul_div_comm, ← sub_div]
  exact div_le_div_of_nonneg_right h (by positivity)

theorem rpf_cost (d R X : ℝ) (hd : 1 ≤ d) (hx : d ≤ X) :
    d*(1+R/d)^2 ≤ 2*(X+R^2) := by
  have hp : 0 < d := by linarith
  field_simp
  nlinarith [sq_nonneg (d-R),mul_le_mul_of_nonneg_right hx hp.le,
             mul_le_mul_of_nonneg_right hd (sq_nonneg R)]

#print axioms rpf_lift
#print axioms rpf_progression
#print axioms rpf_reduction
#print axioms rpf_cross
#print axioms rpf_angle
#print axioms rpf_cost

end GoldbachCollab.MajorBridge
end
