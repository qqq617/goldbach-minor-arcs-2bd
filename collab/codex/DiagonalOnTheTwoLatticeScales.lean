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

theorem rayCompleteDet (m g d n a b A : ℤ) (hab : d*b-a*n=A) :
    d*(m*n+g*b) - n*(m*d+g*a) = A*g := by
  linear_combination g * hab

theorem rayCompleteDifference (m k g d n a b A : ℤ) (hab : d*b-a*n=A) :
    (m*n+g*b)*(k*d+g*a)-(k*n+g*b)*(m*d+g*a) = (k-m)*g*A := by
  linear_combination (k-m)*g * hab

theorem rayCompleteDensity (s : ℝ) (hs : 1 < s) :
    (1-1/s)/(1-1/s^2)=s/(s+1) := by
  have hs' : 0 < s := by linarith
  have h : 0 < 1-1/s^2 := by
    rw [sub_pos, div_lt_iff₀ (by positivity)]
    nlinarith
  apply (div_eq_div_iff (ne_of_gt h) (by positivity)).mpr
  field_simp
  ring

theorem rayCompleteMissing (s H B : ℝ) (hs : 0 < s) :
    s/(s+1)*(H-B/s)+1/(s+1)*B = s/(s+1)*H := by
  field_simp
  ring

theorem rayCompleteLine (m g a b d n V : ℝ) (hv : 0 < V) :
    ((m*d+g*a)^2+((m*n+g*b)/V)^2)*(d^2+(n/V)^2) =
      ((m*d+g*a)*d+(m*n+g*b)*n/V^2)^2 + (g*(d*b-n*a)/V)^2 := by
  field_simp
  ring

theorem rayCompleteFactors (C T N S V A H : ℝ)
    (ht : 0 < T) (hn : 0 < N) (ha : 0 < A)
    (hs : 0 < S) (h : C=N*S) :
    C/T*((T*N*V/A)*S^2+T/N*S)*H =
       ((N^2*S*V/A)*S^2+S^2)*H := by
  rw [h]
  field_simp

theorem rayCompleteDual (s C V A : ℝ)
    (hs : 0 < s) (hc : 0 < C) (hv : 0 < V) (ha : 0 < A) :
    let T := A*s^2/(C*V)
    C/T * (T^2*V/A) = s^2 := by
  dsimp
  field_simp

theorem rayCompleteGap (s f h : ℝ)
    (hs : 0.29989 ≤ s ∧ s ≤ 0.300185) (hf : f ≤ 0.027835)
    (hh : h ≤ 0.152735) :
    2*s+f+h ≤ 0.78094 ∧ 2*s+f+h ≤ 3*s-0.11932 := by
  rcases hs with ⟨_,_⟩
  constructor <;> linarith

end GoldbachCollab.MajorBridge
end
