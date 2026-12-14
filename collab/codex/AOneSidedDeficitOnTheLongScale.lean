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

theorem deficitReflection (W K M D E : ℝ) (h : |W+K-(M+D)| ≤ E) :
    |(M-K)-W| ≤ E+|D| := by
  rw [abs_le] at h ⊢
  constructor <;> linarith [le_abs_self D,neg_le_abs D]

theorem deficitOneSided (W K M E : ℝ) (hw : 0 ≤ W)
    (h : |(M-K)-W| ≤ E) :
    K ≤ M+E ∧ |M-K| ≤ W+E := by
  rw [abs_le] at h
  constructor
  · linarith
  · rw [abs_le]
    constructor <;> linarith

theorem deficitPlaneReduction (d n c x k v A g : ℤ)
    (hk : k ≠ 0) (h : d*(k*x)-(k*c)*n=A*g) (ha : A=k*v) :
    d*x-c*n = v*g := by
  apply mul_left_cancel₀ hk
  linear_combination h + g*ha

theorem deficitTwoDirections (d n e y c x v g t : ℤ)
    (h : d*x-c*n=v*g) (hh : e*x-c*y=v*t) :
    c*(d*y-e*n) = v*(e*g-d*t) ∧ x*(d*y-e*n) = v*(y*g-n*t) := by
  constructor
  · linear_combination e*h - d*hh
  · linear_combination y*h - n*hh

theorem deficitFourthScale (N S F H V : ℝ) :
    (N^2*V*S*F)*((N*S)^2*V*(S*H)^2)*S =
        (N^2*V*S^3)^2*H^2*F := by ring

theorem deficitShortRange (s f z h : ℝ)
    (hs : 0.29989 ≤ s ∧ s ≤ 0.300185)
    (hf : 0.02734 ≤ f ∧ f ≤ 0.027835)
    (hz : 0.28995 ≤ z ∧ z ≤ 0.29005)
    (hh : 0.15224 ≤ h ∧ h ≤ 0.152735) :
    f-s+0.05 ≤ -0.222055 ∧ 1+f-3*s-0.1 ≥ 0.026785 ∧
    z+s ≤ 2*s ∧ z+s-0.05 ≥ s+h ∧
    f-0.05 ≤ -0.022165 ∧ 2*h+f-z-s ≤ -0.246535 := by
  rcases hs with ⟨_,_⟩
  rcases hf with ⟨_,_⟩
  rcases hz with ⟨_,_⟩
  rcases hh with ⟨_,_⟩
  repeat' first | apply And.intro | linarith

theorem deficitRelative (s f h : ℝ) :
    h+(f-s)/2-h = -(s-f)/2 := by ring

theorem deficitCenter (s f h : ℝ)
    (hs : s=0.30) (hf : f=0.0275) (hh : h=0.1525) :
    (s-f)/2=0.13625 ∧ h+(f-s)/2=0.01625 ∧
    h-s/2=0.0025 ∧ h+f-s = -0.12 := by
  repeat' first | apply And.intro | linarith

end GoldbachCollab.MajorBridge
end
