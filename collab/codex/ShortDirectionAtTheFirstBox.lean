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

theorem firstBoxLiftDet (d c x y A g i : ℤ) (h : d*x - c*y = A*g) :
    d * (x+i*c) - c * (y+i*d) = A*g := by
  linear_combination h

theorem firstBoxParallel (d c x y d' y' A g g' : ℤ)
    (h : d*x - c*y = A*g) (h' : d'*x - c*y' = A*g') :
    c*(d*y' - d'*y) = A*(d'*g - d*g') := by
  linear_combination d' * h - d * h'

theorem firstBoxCongruent (d u r l g x y A : ℤ)
    (hv : u-d = l*g) (h : d*x - (u*r)*y = A*g) :
    d*(x-r*y) = g*(A+l*r*y) := by
  linear_combination h + r*y * hv

theorem firstBoxBasis (d y a b m g A : ℤ)
    (h : d*b-a*y = A) :
    d*(m*y+g*b) - (m*d+g*a)*y = g*A := by
  linear_combination g * h

theorem firstBoxScales (z s q f h v : ℝ)
    (hf : f = z+s-q) (hh : h = z+s+q-1) (hv : v = s-h) :
    2*z+s+v = 1+f ∧ 2*z+v = 1+f-s ∧
    2*(z+s)+v = 1+s+f := by
  constructor
  · linarith
  constructor <;> linarith

theorem firstBoxRightWindow (z s q f h v : ℝ)
    (hz : 0.28995 ≤ z ∧ z ≤ 0.29005)
    (hs : 0.29989 ≤ s ∧ s ≤ 0.300185)
    (hq : 0.5624 ≤ q ∧ q ≤ 0.5625)
    (hf : f = z+s-q) (hh : h = z+s+q-1) (hv : v = s-h) :
    0.02734 ≤ f ∧ f ≤ 0.027835 ∧ 0.15224 ≤ h ∧ h ≤ 0.152735 ∧
    0.14745 ≤ v ∧ v ≤ 0.14765 ∧
    2*z+v ≤ 0.72775 ∧ 2*h-s ≤ 0.005285 ∧ 3*h-2*z ≤ -0.12189 := by
  rcases hz with ⟨_,_⟩
  rcases hs with ⟨_,_⟩
  rcases hq with ⟨_,_⟩
  repeat' first | apply And.intro | linarith

theorem firstBoxQuadraticBudget (N S V T Q : ℝ)
    (hn : 0 < N) (hs : 0 < S) (hv : 0 < V)
    (h : T^2*V ≤ N^2*S*Q) :
    (T/(N^2*S^2))^2 ≤ Q/(N^2*S^3*V) := by
  rw [div_pow]
  apply (div_le_div_iff₀ (by positivity) (by positivity)).2
  have h' := mul_le_mul_of_nonneg_left h (show 0 ≤ N^2*S^3 by positivity)
  convert h' using 1 <;> ring

end GoldbachCollab.MajorBridge
end
