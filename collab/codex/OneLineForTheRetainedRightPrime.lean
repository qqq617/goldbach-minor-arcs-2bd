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

theorem retainedRelation (d l r n b A m g : ℤ) (h : d*b-l*r*n=A) :
    d*(m*r*n+g*b)-r*(m*d+g*l)*n=A*g ∧
    l*(m*r*n+g*b) - (m*d+g*l)*b = -m*A := by
  constructor
  · linear_combination g*h
  · linear_combination -m*h

theorem retainedBasisIndex (d l r n b A : ℤ) (h : d*b-l*r*n=A) :
    (r*d)*b-(r*n)*(l*r)=A*r := by
  linear_combination r*h

theorem retainedPointDet (d l r n b A m g i j : ℤ) (h : d*b-l*r*n=A) :
    r*(m*d+g*l)*(i*r*n+j*b)-(m*r*n+g*b)*(r*(i*d+j*l))
      = (m*j-i*g)*A*r := by
  linear_combination (m*j-i*g)*r*h

theorem retainedShortUniqueness (l l' d t : ℤ)
    (hd : 0 < d) (h : l-l'=d*t) (hk : |l-l'| < d) : l=l' := by
  rw [abs_lt] at hk
  by_cases he : t=0
  · rw [he,mul_zero] at h
    linarith
  rcases lt_or_gt_of_ne he with ht|ht
  · have hu : t ≤ -1 := by omega
    nlinarith
  · have hu : 1 ≤ t := by omega
    nlinarith

theorem retainedLiftLine (d l r n b m g j : ℤ) :
    m*r*(n+j*d)+g*(b+j*l*r) =
        (m*r*n+g*b)+j*(r*(m*d+g*l)) := by ring

theorem retainedChartCount (N S V P F : ℝ)
    (hn : 0 < N) (hp : 0 < P) (hf : F=N/P) :
    N*P*S*V=N^2*V*S/F := by
  rw [hf]
  field_simp

theorem retainedBudget (N S V F : ℝ) (hf : 0 < F) :
    (N^2*V*S/F)*(F*S^2)=N^2*V*S^3 := by field_simp

theorem retainedGap (z s f : ℝ)
    (hz : z ≤ 0.29005) (hs : 0.29989 ≤ s) (hf : 0.02734 ≤ f) :
    s-z ≥ 0.00984 ∧ z-f ≤ 0.26271 := by
  constructor <;> linarith

end GoldbachCollab.MajorBridge
end
