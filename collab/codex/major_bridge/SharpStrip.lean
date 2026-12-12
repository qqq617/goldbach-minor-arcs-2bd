import SharpProfile
import SharpMass

/-! Exact inversion and stability away from the two endpoints of the logarithmic window. -/
open Finset Filter
open scoped Classical Topology
noncomputable section
namespace GoldbachCollab.MajorBridge

theorem damping_nonneg {T : ℝ} (hT : 1 ≤ T) (k : ℕ) {n : ℕ} (hn : 1 ≤ n) :
    0 ≤ damping T k n := by
  have hn1 : (1:ℝ) ≤ n := by exact_mod_cast hn
  have hz : (n:ℝ)^(-(1/T):ℝ) ≤ 1 :=
    (Real.rpow_le_rpow_of_exponent_le hn1 (show -(1/T) ≤ 0 by
      exact neg_nonpos.mpr (by positivity))).trans_eq (Real.rpow_zero _)
  exact mul_nonneg (base_nonneg _ _) (pow_nonneg (sub_nonneg.mpr hz) _)

theorem damping_le {T : ℝ} (hT : 1 ≤ T) (k : ℕ) {n : ℕ} (hn : 1 ≤ n) :
    damping T k n ≤ baseMass (1/T) n := by
  have hn1 : (1:ℝ) ≤ n := by exact_mod_cast hn
  have hz : (n:ℝ)^(-(1/T):ℝ) ≤ 1 :=
    (Real.rpow_le_rpow_of_exponent_le hn1 (show -(1/T) ≤ 0 by
      exact neg_nonpos.mpr (by positivity))).trans_eq (Real.rpow_zero _)
  have h1 : 1 - (n:ℝ)^(-(1/T):ℝ) ≤ 1 := sub_le_self _ (by positivity)
  exact mul_le_of_le_one_right (base_nonneg _ _) (pow_le_one₀ (sub_nonneg.mpr hz) h1)

theorem base_inv {u : ℝ} (hu : 0 ≤ u) {n : ℕ} (hn : 1 ≤ n) :
    baseMass u n ≤ (n:ℝ)⁻¹ := by
  have hn1 : (1:ℝ) ≤ n := by exact_mod_cast hn
  exact (Real.rpow_le_rpow_of_exponent_le hn1 (by linarith : -(1+u) ≤ -(1:ℝ))).trans_eq
    (Real.rpow_neg_one _)

theorem damping_mul {T : ℝ} (hT : 1 ≤ T) (k : ℕ) {n : ℕ} (hn : 1 ≤ n) :
    damping T k n * sharp T k (Real.log n) =
      if intervalCut T (Real.log n) then Real.exp (-(T+1)) else 0 := by
  have ht := zero_lt_one.trans_le hT
  have hp : (0:ℝ) < n := by exact_mod_cast hn
  unfold sharp
  split
  · rename_i h
    have h1 : 0 < 1 - Real.exp (-(Real.log n/T)) :=
      lt_of_lt_of_le (by norm_num : (0:ℝ)<1/3) (denom_bound hT h)
    unfold damping profile fall boost
    rw [Real.rpow_def_of_pos hp,Real.rpow_def_of_pos hp,
      show Real.log n * -(1/T) = -(Real.log n/T) by ring,mul_mul_mul_comm,
      ←mul_pow,mul_inv_cancel₀ h1.ne',one_pow,mul_one,←Real.exp_add]
    exact congrArg Real.exp (by field_simp; ring)
  · exact mul_zero _

theorem sharp_cap {T C : ℝ} {k : ℕ} (hc : 1 ≤ C) (hf : OnWindow T (profile T k) C) (y : ℝ) :
    |sharp T k y| ≤ C := by
  unfold sharp
  split
  · exact hf.1 _ (by assumption)
  · rw [abs_zero]; exact zero_le_one.trans hc

theorem sharp_near {T C ρ y : ℝ} {k : ℕ} (hc : 1 ≤ C) (hf : OnWindow T (profile T k) C)
    (hρ : 0 < ρ) (hl : ρ < |y-T/2|) (hu : ρ < |y-T|) :
    ∀ u, |u-y| ≤ ρ → |sharp T k u - sharp T k y| ≤ C * ρ := by
  intro u h
  have hsame : intervalCut T u ↔ intervalCut T y := by
    unfold intervalCut
    rw [abs_le] at h
    rw [lt_abs] at hl hu
    rcases hl with hl|hl <;> rcases hu with hu|hu <;>
      constructor <;> intro hh <;> constructor <;> linarith
  unfold sharp
  rw [hsame]
  split
  · rename_i hy
    exact (hf.2 _ _ (hsame.mpr hy) hy).trans
      (mul_le_mul_of_nonneg_left h (zero_le_one.trans hc))
  · rw [sub_self,abs_zero]; positivity

end GoldbachCollab.MajorBridge
end
