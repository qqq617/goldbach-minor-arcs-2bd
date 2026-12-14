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


theorem initialResidueCount (N S H g B : ℝ)
    (hn : 0 < N) (hs : 0 < S) (hg : 0 < g) :
    ((N^2/g)*(S*B/g))*((N^2*S^3/g)*B*H/S)/(N^2*S^2)^2
         = B^2*H/(g^3*S) := by field_simp

theorem initialResidueGain (f h s : ℝ)
    (hf : f ≤ 0.04776) (hh : h-s ≤ -0.027155) :
    (h-s)/2+(0.78-1/2)*f ≤ -0.0002047 ∧
    h-s+0.027 ≤ -0.000155 := by
  constructor <;> linarith

theorem initialResidueOther (n s q f : ℝ) (hn : n ≤ 0.41010)
    (hs : s ≤ 0.200060) (hq : q ≤ 0.56250) (hf : f ≤ 0.047760) :
    n+q<1 ∧ 3*(n+s)<2 ∧ f<0.14995 := by
  repeat' first | apply And.intro | linarith

theorem initialResidueWiden (N g : ℝ) (hg : 0 < g) (hle : g ≤ N) :
    1+N/g ≤ 2*N/g := by
  field_simp
  linarith

theorem initialResidueCharacter (b j d v : ℤ)
    (h : d*v=j) : d*(v*b)=j*b ∧ (v=0 → j=0) := by
  constructor
  · linear_combination b*h
  · intro hv
    rw [hv,mul_zero] at h
    exact h.symm

theorem initialResidueCut (g d A : ℝ) (hd : 0 < d)
    (hg : g ≤ A*d) : g/d ≤ A := by
  exact (div_le_iff₀ hd).mpr hg

theorem initialResidueCenter (f h s : ℝ) (hf : f=0.0475) (hh : h=0.1725)
    (hs : s=0.20) : (s-h+f)/2=0.0375 ∧
       f+h-s=0.020 ∧ (s-h)/2=0.01375 := by
  repeat' first | apply And.intro | linarith

end GoldbachCollab.MajorBridge
end
