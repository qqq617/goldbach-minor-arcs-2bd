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

theorem gaussianTwoBilinearForms (m g r d n l b u X A : ℤ)
    (hu : u=m*d+g*l) (hx : X=m*r*n+g*b) (h : d*b-l*r*n=A) :
    d*X-r*u*n=A*g ∧ b*u-l*X=A*m := by
  rw [hu,hx]
  constructor
  · linear_combination g*h
  · linear_combination m*h

theorem gaussianCommonFactor (d c x n A g k w z : ℤ)
    (hc : c=k*w) (hx : x=k*z) (h : d*x-c*n=A*g) :
    k ∣ A*g := by
  refine ⟨d*z-w*n, ?_⟩
  rw [hc,hx] at h
  linear_combination -h

theorem gaussianDifference (u d g l m : ℤ)
    (h : u=m*d+g*l) (hg : g ≠ 0) (hl : l ≠ 0) :
    u-m*d ≠ 0 ∧ g ∣ u-m*d := by
  rw [h,add_sub_cancel_left]
  exact ⟨mul_ne_zero hg hl, dvd_mul_right _ _⟩

theorem gaussianRootRatio (N V F S H : ℝ) (h : 0 < F) :
    ((N^2*V*S/F)*F)*((N*S)^2*V*(S*H)^2)*S =
          ((N^2*V*S/F)*F*S^2)^2*H^2 := by
  field_simp

theorem gaussianDenseRate (S F H : ℝ)
    (hs : 0 < S) (hf : 0 < F) (hh : 0 < H) :
    F*S^2*(H/Real.sqrt S)/(S^3*H)= F/(S*Real.sqrt S) := by
  field_simp

theorem gaussianFullTable (s f h : ℝ)
    (hs : 0.29989 ≤ s ∧ s ≤ 0.300185)
    (hf : 0.02734 ≤ f ∧ f ≤ 0.027835)
    (hh : 0.15224 ≤ h ∧ h ≤ 0.152735) :
    0.0021475 ≤ h-s/2 ∧ h-s/2 ≤ 0.00279 ∧
    1.5*s-f ≥ 0.422 ∧ f+s/2-h ≥ 0.02455 := by
  rcases hs with ⟨_,_⟩
  rcases hf with ⟨_,_⟩
  rcases hh with ⟨_,_⟩
  repeat' first | apply And.intro | linarith

theorem gaussianCenterRate (s f h : ℝ)
    (hs : s=0.30) (hf : f=0.0275) (hh : h=0.1525) :
    1.5*s-f=0.4225 ∧ s+h-f=0.425 ∧
    (s+h-f)-(1.5*s-f)=0.0025 := by
  repeat' first | apply And.intro | linarith

end GoldbachCollab.MajorBridge
end
