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

theorem lineMissingPoint (d r l b n A i : ℤ) (h : d*b-l*r*n=A) :
    b*(r*(d+i*l))-l*r*(r*n+i*b)=r*A := by
  linear_combination r*h

theorem lineFractionDifference (d r l b n A i j : ℤ)
    (h : d*b-l*r*n=A) :
    (r*n+i*b)*(r*(d+j*l))-(r*n+j*b)*(r*(d+i*l))=r*A*(i-j) := by
  linear_combination r*(i-j)*h

theorem lineFourierCRT (s t a b x y i u v : ℤ) :
    i*(a*t*x+b*s*y) + s*t*(u+v) =
      (i*a*x+s*u)*t+(i*b*y+t*v)*s := by
  ring

theorem lineFirstPole (s t a b j : ℤ) (h : a*t+b*s=1) :
    t ∣ (s*j)*b-j := by
  refine ⟨-a*j, ?_⟩
  linear_combination j*h

theorem lineMixedProducts (u v S : ℝ) (h : u^2+v^2 ≤ 2*S) :
    |u*v| ≤ S := by
  rw [abs_le]
  constructor <;> nlinarith [sq_nonneg (u+v), sq_nonneg (u-v)]

theorem lineRemovedRatio (F S H I : ℝ) (hf : 0 < F) (hs : 0 < S) :
    ((F/S^2)*I*(S^3*H))/(F*S^2)=I*H/S ∧
    ((F/S^2)*S*S)^2*(S/F)*S^2*H/(F*S^2)^2=H/(F*S) := by
  constructor <;> field_simp

theorem lineShortBudget (s f h : ℝ) (hs : 0.29989 ≤ s)
    (hf : 0.02734 ≤ f) (hh : h ≤ 0.152735) :
    (h-s-f)/2 ≤ -0.0872475 ∧ h-s ≤ -0.147155 ∧
      0.14+h-s ≤ -0.007155 := by
  repeat' first | apply And.intro | linarith

theorem lineUnitInterval (s f v : ℝ)
    (hs : s=0.30) (hf : f=0.0275) (hv : v=0.1475) :
    2*s-f=0.5725 ∧ v-0.001=0.1465 ∧ 2*s-f-v=0.425 := by
  repeat' first | apply And.intro | linarith

end GoldbachCollab.MajorBridge
end
