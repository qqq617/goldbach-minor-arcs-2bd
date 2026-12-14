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

theorem lastFrequencyLift (u l g d a r A : ℤ)
    (hd : d=u-l*g) (ha : d*a ≡ 1 [ZMOD r]) :
    A*(u*a-1) ≡ A*(l*g*a) [ZMOD r] := by
  rw [Int.modEq_iff_dvd] at ha ⊢
  obtain ⟨t,ht⟩ := ha
  refine ⟨A*t,?_⟩
  rw [hd] at ht
  linear_combination A*ht

theorem lastFrequencyCRT (l r x y a u : ℤ) (h : l*x+r*y=1) :
    (a*l*x+u*r*y)-a=r*y*(u-a) ∧
    (a*l*x+u*r*y)-u=l*x*(a-u) := by
  constructor
  · linear_combination a*h
  · linear_combination u*h

theorem lastFrequencyRecovery (A l l' x z z' : ℤ)
    (h : x*l+A=z) (h' : x*l'+A=z') :
    x*(l-l')=z-z' := by linear_combination h-h'

theorem lastFrequencyCost (N S F H J : ℝ) (hf : 0 < F) (hs : 0 < S) :
    (F/S)^2*(N^2*S/F*S*J)*((N*S)^2*(S*H)^2) =
          (N^2*S^3)^2*(F*J*H^2/S^2) := by
  field_simp

theorem lastFrequencySimple (S F H J : ℝ)
    (hs : 0 < S) (hf : 0 < F) (h : J ≤ S/F) :
    F*J*H^2/S^2 ≤ H^2/S := by
  have hh := (le_div_iff₀ hf).mp h
  field_simp
  nlinarith [mul_le_mul_of_nonneg_right hh (sq_nonneg H)]

theorem lastFrequencyInteger (N P S F : ℝ)
    (h : P*F=N) :
    N*P*S*S^2*F=N^2*S^3 := by
  linear_combination N*S^3*h

theorem lastFrequencyWindow (s f h : ℝ) (hs : 0.29989 ≤ s)
    (hf : f ≤ 0.027835) (hh : h ≤ 0.152735) :
    2*s-f-2*h ≥ 0.266475 ∧ f+0.266+2*h-2*s ≤ -0.000475 := by
  constructor <;> linarith

theorem lastFrequencyCenter (s f h : ℝ)
    (hs : s=0.30) (hf : f=0.0275) (hh : h=0.1525) :
    s-f=0.2725 ∧ 2*s-f-2*h=0.2675 ∧
    (f+0.2665+2*h-2*s)/2= -0.0005 := by
  repeat' first | apply And.intro | linarith

end GoldbachCollab.MajorBridge
end
