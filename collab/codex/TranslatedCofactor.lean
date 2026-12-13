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


/-! Parts of the translated divisor average and common congruence in 430. -/

theorem transco_factor (a d z h : ℤ) (hd : d ≠ 0) :
    d*a ∣ d*z-d*h ↔ a ∣ z-h := by
  rw [← mul_sub,mul_dvd_mul_iff_left hd]

theorem transco_true (A n l p a h : ℤ) (x y : ℤ) (hap : x*a + y*(l*p) = 1)
    (hpl : ∃ r s : ℤ, r*p + s*l = 1) :
    l*p ∣ A-n ∧ a ∣ A-n-l*h ↔ l*a ∣ A-n-l*h ∧ p ∣ A-n := by
  constructor
  · rintro ⟨⟨b,hb⟩,⟨c,hc⟩⟩
    refine ⟨?_,l*b,?_⟩
    · refine ⟨x*(p*b-h)+y*p*c,?_⟩
      linear_combination x*a*hb + y*l*p*hc - (A-n-l*h)*hap
    · linear_combination hb
  · rintro ⟨⟨b,hb⟩,⟨c,hc⟩⟩
    refine ⟨?_,l*b,?_⟩
    · rcases hpl with ⟨r,s,hpl⟩
      refine ⟨r*(a*b+h)+s*c,?_⟩
      linear_combination r*p*hb + s*l*hc - (A-n)*hpl
    · linear_combination hb

theorem transco_variance (H a : ℝ) :
    H/a*(1-H/a) = H/a-(H/a)^2 := by ring

theorem transco_rate (H V : ℝ) (hh : 0 < H) (hv : 0 < V) :
    (H*V)/(H*V)^2 = 1/(H*V) := by field_simp

theorem transco_mean (a : ℝ) (ha : 1 < a) : 1/(a-1)-1/a=1/(a*(a-1)) := by
  have ht : 0 < a-1 := by linarith
  have ha' : 0 < a := by linarith
  field_simp
  ring

theorem transco_lift (m A l a g u i c : ℤ) (he : m*c = A*(1+l*a*g*u*i)) :
    l*a*u ∣ m*c-A := by
  refine ⟨A*g*i,?_⟩
  linear_combination he

theorem transco_corr (m A l a g u v i c z h k : ℤ)
    (he : m*c = A*(1+l*a*g*u*i)) (hz : c*u*v*z+h = a*k) :
    l*a ∣ (m+l*u*v*z)*c-(A-l*h) := by
  refine ⟨A*g*u*i+k,?_⟩
  linear_combination he + l*hz

theorem transco_both (m l u v z : ℤ) :
    l*u*v ∣ (m+l*u*v*z)-m := by
  refine ⟨z,?_⟩
  ring

theorem transco_frequency (m A l a g u v i c z j : ℤ)
    (he : m*c=A*(1+l*a*g*u*i)) :
    j*(m+l*u*v*z)*c = A*j + l*a*u*(A*g*j*i)+l*u*v*c*(j*z) := by
  linear_combination j*he

theorem transco_zero (a j z : ℤ) : a ∣ (a*j)*z := by
  refine ⟨j*z,?_⟩
  ring

theorem transco_exp (q : ℝ) (hq : q ≤ 9/16) :
    2*(2/100) - (1-q) ≤ -159/400 := by linarith

end GoldbachCollab.MajorBridge
end
