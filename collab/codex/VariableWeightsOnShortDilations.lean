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


theorem variableDilationDifference (a b s t x y : ℤ) :
    a*x-b*y-(a*t-b*s)*x*y = a*x*(1-t*y)-b*y*(1-s*x) := by ring

theorem variableDilationDiagonal (a b c x : ℤ) :
    a*c*x-b*c*x=(a-b)*(c*x) := by ring

theorem variableDilationEnergy (w d : ℝ) (h : d ≠ 0) :
    d*(w/d)^2=w^2/d := by field_simp

theorem variableDilationSquare (w q : ℝ) (h : w^2 ≤ q*w) (hp : 0 < w) :
    w ≤ q := by nlinarith

theorem variableDilationZerofreq (N S H : ℝ) (hn : N ≠ 0) (hs : S ≠ 0) :
    N*S*N*(S*H)/(N^2*S^3)=H/S := by field_simp

theorem variableDilationSamePrime (N S H : ℝ) (hn : N ≠ 0) (hs : S ≠ 0) :
    (N*S)^2*S*H^3*(N*S*N)/(N^2*S^3)^2=H^3/S^2 := by field_simp

theorem variableDilationSamePrimeMargin (h s r : ℝ)
    (hh : h ≤ 152735/1000000) (hs : 29989/100000 ≤ s) (hr : r ≤ 127/1000) :
    r+3*h-2*s ≤ -(14575/1000000) := by linarith

theorem variableDilationZeroMargin (h s r : ℝ)
    (hh : h ≤ 152735/1000000) (hs : 29989/100000 ≤ s) (hr : r ≤ 127/1000) :
    r+2*h-2*s ≤ -(167310/1000000) := by linarith

theorem variableDilationNoGain (x d : ℝ) (hd : d ≠ 0) :
    d*((x*d)^2/d)=(x*d)^2 := by field_simp

end GoldbachCollab.MajorBridge
end
