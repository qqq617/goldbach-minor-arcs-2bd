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


theorem outerPrimeReciprocity (g r b a t : ℤ) (h : r*b+g*a=1+g*r*t) :
    r*b-1=-g*a+g*r*t := by linear_combination h

theorem outerPrimeUniqueReduction (m j d e f : ℤ)
    (hp : m ∣ j*d+e) (he : m ∣ e) (hf : d*f % m=1 % m) :
    m ∣ j := by
  have h : m ∣ j*d := by
    simpa using dvd_sub hp he
  have hm : m ∣ d*f-1 := Int.modEq_iff_dvd.mp (show (1 : ℤ) ≡ d*f [ZMOD m] from hf.symm)
  convert dvd_sub (dvd_mul_of_dvd_left h f) (dvd_mul_of_dvd_right hm j) using 1
  ring

theorem outerPrimePowerful (x u v y : ℝ)
    (hx : x=u^2*v^3) (hv : 1 ≤ v)
    (hy : x ≤ y) : (u*v)^2 ≤ y := by
  calc
    _ ≤ x := by rw [hx]; nlinarith [mul_nonneg (sq_nonneg (u*v)) (sub_nonneg.mpr hv)]
    _ ≤ _ := hy

theorem outerPrimeExponent (s f : ℝ) (hs : 0.199815 ≤ s) (hf : f ≤ 0.047760) :
    s-4*f ≥ 0.008775 := by linarith

theorem outerPrimeNormalization (G J S : ℝ)
    (hg : 0 < G) :
    J^2*(S*G^2)/G^4=S*(J/G)^2 ∧ J*(S*G)/G^2=S*J/G := by
  constructor <;> field_simp

theorem outerPrimeWeighted (n w t : ℝ)
    (hn : 0 ≤ n) (hnw : n ≤ w*t) :
    n^2 ≤ w^2*t^2 := by
  rw [← mul_pow]
  exact pow_le_pow_left₀ hn hnw _

theorem outerPrimeSparse (G S J : ℝ)
    (hg : 0 < G) :
    (S*J/G)*(S^2) = S^3*J/G := by field_simp

theorem outerPrimeIdentity (G J N S H : ℝ)
    (hg : 0 < G) (hs : 0 < S) (hn : 0 < N) :
    ((N*S)^2*S^6*(J/G)*H^2)/(N^2*S^3)^2 =
         S^2*H^2/N^2*(J/G) := by
  field_simp

end GoldbachCollab.MajorBridge
end
