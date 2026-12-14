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

theorem bothPeriodsBox (s F : ℝ) (hs : 0 < s) (hf : 0 < F) :
    F/s^2 * (s^2/F)*s^2/s^2=1 ∧ s^2/F/s=s/F := by
  constructor <;> field_simp

theorem bothPeriodsLower (s F : ℝ) (hs : 0 < s) (hf : 1 ≤ F)
    (m g : ℝ) :
    (s/F)^2*(m^2+g^2) ≤ (s/F*m)^2+(s*g)^2 := by
  have hf' : 0 < F := by linarith
  have ht : (s/F)^2 ≤ s^2 := by
    have h1 := (div_le_iff₀ hf').mpr (show s ≤ s*F by nlinarith)
    have h2 : 0 < s/F := by positivity
    nlinarith
  nlinarith [mul_le_mul_of_nonneg_right ht (sq_nonneg g)]

theorem bothPeriodsMain {ι : Type} (I : Finset ι) (b : ι → ℝ)
    (s H : ℝ) (h : ∑ i ∈ I, b i = s*H) :
    ∑ i ∈ I, (s-1)*b i = s*(s-1)*H := by
  rw [← Finset.mul_sum,h]
  ring

theorem bothPeriodsDensity (s H : ℝ) (hs : 0 < s) :
    s*(s-1)*H=s^2*(1-1/s)*H := by field_simp

theorem bothPeriodsBudget (F S H : ℝ) (hf : 0 < F)
    (hs : 0 < S) (hh : 0 < H) :
    (F*S*H)/(F*S^2)=H/S ∧ F*S^2/(S^3*H)=F/(S*H) := by
  constructor <;> field_simp

theorem bothPeriodsScale (s f h : ℝ)
    (hs : 0.29989 ≤ s ∧ s ≤ 0.300185)
    (hf : 0.02734 ≤ f ∧ f ≤ 0.027835) (hh : h ≤ 0.152735) :
    s-f ≥ 0.272055 ∧ h-s ≤ -0.147155 ∧
      2*s+f ≤ 0.628205 ∧ 3*s+h ≤ 1.05329 := by
  rcases hs with ⟨_,_⟩
  rcases hf with ⟨_,_⟩
  repeat' first | apply And.intro | linarith

theorem bothPeriodsAgainstMain (W K M E : ℝ)
    (h : |W+K-M| ≤ E) (hl : -E ≤ W) :
    K ≤ M + 2*E ∧ |M-K| ≤ W+3*E := by
  rw [abs_le] at h
  constructor
  · linarith
  · rw [abs_le]
    constructor <;> linarith

end GoldbachCollab.MajorBridge
end
