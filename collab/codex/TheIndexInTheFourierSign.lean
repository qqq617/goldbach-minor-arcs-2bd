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

theorem detSignCoords (d a n b i j m k A : ℤ) (h : d*b - a*n = A) :
    (i*d+j*a)*(m*n+k*b)-(i*n+j*b)*(m*d+k*a) = (i*k-j*m)*A := by
  linear_combination (i*k-j*m) * h

theorem detSignAdjugate (d a n b i j A : ℤ) (h : d*b - a*n = A) :
    (b*(d*i+a*j)-a*(n*i+b*j) = A*i) ∧
    (-n*(d*i+a*j)+d*(n*i+b*j) = A*j) := by
  constructor
  · linear_combination i * h
  · linear_combination j * h

theorem detSignRotation (d a n b i j A : ℝ) (h : d*b - a*n = A) :
    b*(-j) - n*i = -(n*i+b*j) ∧
    -(a*(-j))+d*i = d*i+a*j ∧ d*b = A+a*n := by
  refine ⟨by ring, by ring, ?_⟩
  linarith

theorem detSignArea (C V A m : ℝ)
    (hc : 0 < C) (hv : 0 < V) (ha : 0 < A) (hm : 0 < m) :
    let D := A*m/(C*V)
    C^2*V/(A*m) = C/D ∧ A*m/(D*V) = C ∧ (C/D)*(D^2*V/A) = m := by
  dsimp
  refine ⟨?_, ?_, ?_⟩ <;> field_simp

theorem detSignMobiusPair (p q : ℝ → ℝ) (s t : ℝ)
    (h : ∀ r, q r = p r - p (s*r)) (r : ℝ) :
    q r - q (t*r) = p r - p (s*r) - p (t*r) + p (s*t*r) := by
  rw [h,h]
  ring

theorem detSignNorm (C D r : ℝ)
    (hc : 0 < C) (hd : 0 < D) (hr : 0 < r) :
    (C/(r*D))*((r*D)^2) = r*C*D ∧
    (C/(r*D))*(r*D) = C := by
  constructor <;> field_simp

theorem detSignWindow {C S N A F V : ℝ}
    (hn : 0 < N) (hs : 0 < S) (hv : 0 < V) (hf : 0 < F)
    (h : N^2*S*V = A*F) (hc : C = N*S) :
    A*S^2/(C*V) = C*S/F := by
  rw [hc]
  field_simp
  linarith

end GoldbachCollab.MajorBridge
end
