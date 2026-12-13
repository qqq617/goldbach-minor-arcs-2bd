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


theorem dps_num (s n a a' u u' r r' x y : ℤ)
    (hx : a*u = n*r+s*x) (hy : a'*u' = n*r'+s*y) :
    s ∣ a*u*r'-a'*u'*r := by
  refine ⟨x*r'-y*r, ?_⟩
  linear_combination r'*hx-r*hy

theorem dps_den (s n a a' u u' r r' x y : ℤ)
    (hx : r = n*a*u+s*x) (hy : r' = n*a'*u'+s*y) :
    s ∣ a*u*r'-a'*u'*r := by
  refine ⟨a*u*y-a'*u'*x, ?_⟩
  linear_combination a*u*hy-a'*u'*hx

theorem dps_reduced (s b n i v r w : ℤ) (hi : i*(v*r)=1+b*s*w) :
    i*(v*r)*n = n+s*(b*w*n) := by
  linear_combination n*hi

theorem dps_collisions (P U R S : ℝ) (hp : 0 < P) (hs : 0 < S) :
    P^2*(P*(U/P)*R)*(1+U*R/S)=P^2*U*R*(1+U*R/S) := by
  field_simp

theorem dps_cut (s p r u : ℝ) (hp : 0 ≤ p)
    (hr : 3*p/2+r ≤ 3*s/4) (hu : u ≤ s/4-p/2) :
    p+r ≤ 3*s/4 ∧ p+u+r ≤ s := by
  constructor <;> linarith
end GoldbachCollab.MajorBridge
end
