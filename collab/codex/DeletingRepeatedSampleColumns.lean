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


theorem sampleFractionDifference (u g h l m : ℤ) :
    g*(u-m*h)-h*(u-l*g) = u*(g-h)+(l-m)*g*h := by ring

theorem sampleColumnDet (u g h l m : ℤ)
    (h₁ : g*(u-m*h)=h*(u-l*g)) : u*(g-h) = (m-l)*g*h := by
  linear_combination h₁

theorem sampleOvercount (a : ℕ) (h : 2 ≤ a) : a ≤ a*(a-1) := by
  have h1 : 1 ≤ a-1 := by omega
  simpa using Nat.mul_le_mul_left a h1

theorem sampleLiftRank (a b : ℝ) : 2*a*b ≤ a^2+b^2 := by
  nlinarith [sq_nonneg (a-b)]

theorem sampleFrobeniusRatio (N S H L F : ℝ)
    (hn : 0<N) (hs : 0<S) :
    (N*S*F*L)*((N*S)^2*(S*H)^2)/(N^2*S^3)^2
        = L*F*H^2/(N*S) := by field_simp

theorem sampleCollisionRatio (N S H : ℝ) (hn : 0<N) (hs : 0<S) :
    N^3*((N*S)^2*(S*H)^2)/(N^2*S^3)^2
        = N*H^2/S^2 := by field_simp

theorem sampleExponentSaving (z s h : ℝ)
    (hz : z ≤ 29005/100000) (hs : 29989/100000 ≤ s)
    (h₁ : 2*h-s ≤ 5285/1000000) :
    z+2*h-2*s ≤ -4555/1000000 := by linarith

theorem sampleRankSaving (s f z h : ℝ)
    (hp : 262215/1000000 ≤ z-f) (h₁ : 2*h-s ≤ 5285/1000000) :
    2568/10000+f+2*h-z-s ≤ -13/100000 := by linarith

end GoldbachCollab.MajorBridge
end
