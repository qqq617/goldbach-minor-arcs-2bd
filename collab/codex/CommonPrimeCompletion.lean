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


theorem cp_inverse_shift (p b x y z : ℤ) (h : x*y = 1+p^2*b*z) :
    (x+p*b)*(y-p*b*y^2) = 1+p^2*b*(z-p*b*y*z-b*y^2) := by
  linear_combination (1-p*b*y)*h

theorem cp_phase_shift (p b x y a j : ℤ) :
    (p*a)*(y-p*b*y^2)+j*(x+p*b) =
    (p*a*y+j*x)+j*(p*b)-(p^2*b)*(a*y^2) := by
  ring

theorem cp_swap (c d r s z : ℤ) (h : r*d+s*c = 1+z*c*d) (n : ℤ) :
    n*r*d = -n*s*c+n+n*z*c*d := by
  linear_combination n*h

theorem cp_product (x p a a' y z h k : ℤ) :
    a*(p*z)*h-a'*(p*y)*k = p*(a*z*h-a'*y*k) ∧
    a*(z*x)*h-a'*(y*x)*k = x*(a*z*h-a'*y*k) := by
  constructor <;> ring

theorem cp_shared_bounds (x p e g : ℝ) (hx : 0.14284 ≤ x) (hu : x ≤ 0.14582)
    (hp : p ≤ 0.5) (he : e ≤ 0.0625) (hg : 0 ≤ g) (hf : g ≤ x-e) :
    let h := x+2*p+e-1
    let a := 3*x+p+e-1
    let b := a+7/64+7/64*(x-e-g)-x/2
    b-x+(h-x)/2 ≤ -0.069 ∧ b+g-2*x+h/2 ≤ -0.0677 ∧
      p+e+x-1 ≤ -0.291 ∧ h-2*x ≤ -0.0803 ∧ e-x ≤ -0.0803 := by
  dsimp
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith
end GoldbachCollab.MajorBridge
end
