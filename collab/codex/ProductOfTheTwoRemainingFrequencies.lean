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


theorem productFrequenciesNormalize (N S H G J K : ℝ)
    (hn : 0 < N) (hs : 0 < S) (hG : 0 < G) (hH : 0 < H) :
    ((N*S)^2*S^2*(J/G)*S^2*(S*H*K))/(N^2*S^3)^2 =
          (H^2*S^3/N^2)*(J*K/(G*S*(H*S))) := by
  field_simp

theorem productFrequenciesMultiples (S H G J K : ℝ)
    (hs : 0 < S) (hG : 0 < G) (hH : 0 < H) :
    J*K/S^3 = (G*H/S)*(J*K/(G*S*(H*S))) := by field_simp

theorem productFrequenciesRatio (n a b c : ℝ)
    (h : b+c=n*a) : (n*a-b)*a=c*a := by
  linear_combination -a*h

theorem productFrequenciesSlope (x y : ℝ) :
    (1-7/64)*x+(1/2-7/64)*y=(25/64)*(57/25*x+y) := by ring

theorem productFrequenciesCut (x y : ℝ) (hy : 0 ≤ y) (hh : 0.162 ≤ 57/25*x+y) :
    0.071 ≤ x+y ∧ 0.06328125 ≤ (1-7/64)*x+(1/2-7/64)*y := by
  constructor <;> linarith

theorem productFrequenciesMargin (n s f h : ℝ)
    (hn : 0.40990 ≤ n) (hs : 0.199815 ≤ s) (hu : s ≤ 0.200060)
    (hf : f ≤ 0.04776) (hh : h ≤ 0.17266) :
    3*s>1/2 ∧ f+h-s ≤ 0.020605 ∧
    h+3*s/2-n ≤ 0.06285 ∧ h+3*s/2-n-0.06328125 ≤ -0.00043125 := by
  repeat' first | apply And.intro | linarith

theorem productFrequenciesTiny (s f h : ℝ)
    (hs : 0.199815 ≤ s) (hf : 0.047215 ≤ f) (hh : h ≤ 0.17266) :
    2*0.037+h-f-s ≤ -0.000370 := by linarith

theorem productFrequenciesCenter (g f h s n : ℝ)
    (hg : g=f) (hf : f=0.0475) (hh : h=0.1725)
    (hs : s=0.2) (hn : n=0.41) :
    g+s+h+s-0.162=0.458 ∧ h+3*s/2-n+(g+h-s)/2=0.0725 := by
  constructor <;> linarith

end GoldbachCollab.MajorBridge
end
