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


theorem characterRationalDifference (a b s t : ℝ)
    (hs : s ≠ 0) (ht : t ≠ 0) :
    a/s-b/t=(a*t-b*s)/(s*t) := by field_simp

theorem characterUniqueLift (a b l m s t : ℤ)
    (h : a*t-b*s=l*t-m*s) : (a-l)*t=(b-m)*s := by
  linear_combination h

theorem characterFiniteInverse (c u v a b s t : ℤ)
    (h : s*u=1+c*a) (g : t*v=1+c*b) :
    s*t*(u*v) = 1+c*(a+b+c*a*b) := by
  rw [show s*t*(u*v)=(s*u)*(t*v) by ring,h,g]
  ring

theorem characterRealDifference (u v a b c d : ℝ) :
    a*(u*v)-b*(c*d)=u*(a*v)-d*(b*c) := by ring

theorem characterSampleUnit (u g l : ℤ) :
    u-l*g=u+(-l)*g := by ring

theorem characterSampleScale (N S H : ℝ) (hn : 0<N) (hs : 0<S) :
    (N*S*N*(S*H))/(N^2*S^3) = H/S := by field_simp

theorem characterVolumeTest (N S H : ℝ) (hn : 0<N) (hs : 0<S) :
    S^3*H/(N*S)^2=S*H/N^2 := by field_simp

theorem characterVolumeSavings (z s h : ℝ)
    (hz : 28995/100000 ≤ z) (hs : s ≤ 300185/1000000)
    (hh : h ≤ 152735/1000000) : s+h-2*z ≤ -12698/100000 := by
  linarith

theorem characterThreshold (h s : ℝ) (ht : 2*h-s ≤ 5285/1000000) :
    h-s/2≤5285/2000000 := by linarith

end GoldbachCollab.MajorBridge
end
