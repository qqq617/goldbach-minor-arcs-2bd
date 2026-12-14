import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.NormNum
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

theorem ohe_tilt : (1:ℝ) ≤ Real.log 3 := by
  have h : Real.log ((16/15:ℝ)^16) ≤ Real.log 3 :=
    Real.log_le_log (by norm_num) (by norm_num)
  have h' := Real.log_le_sub_one_of_pos (by norm_num : (0:ℝ) < (16/15)⁻¹)
  rw [Real.log_pow] at h
  rw [Real.log_inv] at h'
  norm_num at h h'
  linarith

theorem ohe_high (x y : ℝ) (hx : 0 ≤ x) (hy : 7*x ≤ y) :
    6*x-y*Real.log 3 ≤ -x := by
  nlinarith [ohe_tilt]

theorem ohe_width (q : ℝ) (hq : 0 < q) :
    q * (q*(1/q^3)) = 1/q ∧ q^2*(q^3/q^4)^4 ≤ 1/q^2 := by
  constructor
  · field_simp
  · exact le_of_eq (by field_simp)

theorem ohe_no_clip (b x y : ℝ) (hb : 1866/4000 < b)
    (hx : 1/16-1/4000 ≤ x) (hy : y ≤ 2115/4000) :
    y < x+b := by linarith

theorem ohe_unit (p d c : ℕ)
    (h : p*d ∣ c) : d ∣ c ∧ p ∣ c := by
  exact ⟨dvd_trans (dvd_mul_left d p) h,dvd_trans (dvd_mul_right p d) h⟩

theorem ohe_support {ι : Type*} (S : Finset ι)
    (a x : ι → ℝ) (U V : ℝ) (W : ℝ → ℝ)
    (hlo : ∀ t ≤ V, W t = 1) (hhi : ∀ t > U, W t = 0)
    (hh : ∀ i ∈ S, a i ≠ 0 → V < x i → U < x i) :
    (∑ i ∈ S, if x i ≤ U then a i else 0) =
    ∑ i ∈ S, a i*W (x i) := by
  refine sum_congr rfl fun i hi => ?_
  by_cases hx : x i ≤ U
  · by_cases ha : a i = 0
    · simp [ha]
    have hv : x i ≤ V := le_of_not_gt fun ht => not_lt.mpr hx (hh i hi ha ht)
    simp [hx,hlo _ hv]
  · simp [hx,hhi _ (lt_of_not_ge hx)]

theorem ohe_loss (a b c d e x y z : ℝ)
    (h₁ : |a-b-c-d| ≤ x) (h₂ : |c-e| ≤ y) (h₃ : |d| ≤ z) :
    |a-b-e| ≤ x+y+z := by
  rw [abs_le] at h₁ h₂ h₃ ⊢
  constructor <;> linarith

theorem ohe_scales :
    (1:ℝ)/2 + 19/100 + 51/1000 + 1/4 + 8/1000 < 1 ∧
      (1-111/256)/3 < (19:ℝ)/100 ∧
      (55:ℝ)/1000 < 1-1/10 := by norm_num
end GoldbachCollab.MajorBridge
end
