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


theorem primeDiffReduced (s t a b m n d k v : ℤ)
    (h : m*(a*t-b*s)=d*k) (hv : s*t*n=d*v) :
    k*(s*t*n)=v*m*(a*t-b*s) := by
  linear_combination k*hv-v*h

theorem primeDiffShort (s t a b x y m n p q : ℤ)
    (he : (a*t-b*s)*m*q=(x*t-y*s)*p*n) :
    t*(a*m*q-x*p*n)=s*(b*m*q-y*p*n) := by linear_combination he

theorem primeDiffGap (S d t : ℝ) (ht : S ≤ t) (h : |d| < S)
    (alt : d=0 ∨ t ≤ |d|) : d=0 := by
  rcases alt with h'|h'
  · exact h'
  · linarith

theorem primeDiffScaleCancel (e a b m n : ℤ) :
    (e*a)*m*(e*n)*b=(e*b)*m*(e*n)*a := by ring

theorem primeDiffFactor (e d m n : ℤ) :
    (e*d)*m*n=e*n*(d*m) := by ring

theorem primeDiffWeight (a b d : ℝ) (h : 0 < d) :
    2*a*b ≤ d*a^2+b^2/d := by
  have hx := sq_nonneg (d*a-b)
  have hx' : 2*a*b-d*a^2 ≤ b^2/d := by
    rw [le_div_iff₀ h]
    nlinarith
  linarith

theorem primeDiffVolume (S H M R : ℝ) (hp : S ≠ 0) (hr : R ≠ 0) :
    (4*S^2*R)^2*(4*H*M/(S*R))=64*S^3*H*M*R := by field_simp; ring

theorem primeDiffMargin (z s q : ℝ) (hz : 28995/100000 ≤ z)
    (hs : s ≤ 300185/1000000) (hq : q ≤ 5625/10000) :
    12708/100000 ≤ 2*z-s-(z+s+q-1) := by linarith

theorem primeDiffHeightMargin (v b : ℝ) (hv : 14745/100000 ≤ v)
    (hb : b ≤ 127/1000) : 2045/100000 ≤ v-b := by linarith

end GoldbachCollab.MajorBridge
end
