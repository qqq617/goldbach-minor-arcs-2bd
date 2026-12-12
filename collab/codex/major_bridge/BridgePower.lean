import BridgeEnergy

/-! Explicit power savings, including the floor and the base-two logarithm. -/
open Finset MeasureTheory Filter
open scoped Classical
open GoldbachB13Mid GoldbachCollab.Moments.A19
open B13BilateralVaughanReductionProof
open DyadicMixedB4Scale DyadicMixedB4PairIntegral DyadicMixedB4EnergyTail
open DyadicMixedB4ArcCenters DyadicMixedB4Fourier DyadicMixedB4ArcDecomposition
open DyadicMixedB4YoungIntegral

noncomputable section
namespace GoldbachCollab.MajorBridge

theorem U_le (n : ℕ) : (U n : ℝ) ≤ (n : ℝ)^(1/16:ℝ) :=
  Nat.floor_le (by positivity)

theorem Q_le (n : ℕ) : (cutoffB n : ℝ) ≤ (n : ℝ)^(1/3:ℝ) :=
  Nat.floor_le (by positivity)

theorem width_upper {n : ℕ} (hn : 1 < n) :
    (cutoffH n : ℝ) ≤ 4096 * (n : ℝ)^(1/3:ℝ) * logBudget n ^ 2 := by
  have hn0 : 0 < n := by omega
  have hlog := (log2_le_four_log n hn).trans (mul_le_mul_of_nonneg_left
    (DyadicMixedB4TailScale.log_le_logBudget hn0 le_rfl) (by norm_num : (0:ℝ) ≤ 4))
  unfold cutoffH
  push_cast
  calc
    _ ≤ 256 * (n : ℝ)^(1/3:ℝ) * (4 * logBudget n)^2 := by
      have hb := Q_le n
      gcongr
    _ = _ := by ring

theorem width_lower {n : ℕ} (hn : 1 < n) :
    (U n : ℝ) * n * rad n ≤ cutoffH n := by
  have hn1 : (1:ℝ) ≤ n := by exact_mod_cast hn.le
  have hn0 : (0:ℝ) < n := by linarith
  have hlog : (1:ℝ) ≤ Nat.log 2 (n+2) := by
    exact_mod_cast Nat.log_pos (by decide : 1 < 2) (by omega : 2 ≤ n+2)
  have hb : (n : ℝ) ^ (1 / 3 : ℝ) / 2 ≤ cutoffB n :=
    floor_half_le (Real.one_le_rpow hn1 (by norm_num))
  unfold rad
  calc
    _ ≤ (n:ℝ)^(1/16:ℝ) * (n:ℝ) * ((n:ℝ)^(3/4:ℝ))⁻¹ :=
      mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right (U_le n) hn0.le) (by positivity)
    _ = (n:ℝ)^(5/16:ℝ) := by
      rw [← Real.rpow_neg hn0.le, ← Real.rpow_add_one hn0.ne', ← Real.rpow_add hn0]
      norm_num
    _ ≤ (n:ℝ)^(1/3:ℝ) := Real.rpow_le_rpow_of_exponent_le hn1 (by norm_num)
    _ ≤ 256 * (cutoffB n:ℝ) := by linarith [Nat.cast_nonneg (α:=ℝ) (cutoffB n)]
    _ ≤ _ := by
      unfold cutoffH
      push_cast
      exact le_mul_of_one_le_right (by positivity) (one_le_pow₀ hlog)

theorem width_eventually : ∀ᶠ n : ℕ in atTop, 2 * height n * cutoffH n ≤ n := by
  have lim := eventually_power_log_budget_at_exponent (p := 43/48) (t := 1/100)
    (a := 0) (b := 2) (by norm_num) (by norm_num) (D := 1) le_rfl
    (K := 8192) (by norm_num) (e := 1) (by norm_num)
  filter_upwards [eventually_ge_atTop 2,lim] with n hn h
  have hn0 : (0:ℝ) < n := by exact_mod_cast (show 0<n by omega)
  suffices 2 * (height n : ℝ) * cutoffH n ≤ n by exact_mod_cast this
  calc
    _ ≤ 2 * (n:ℝ)^(9/16:ℝ) * (4096 * (n : ℝ)^(1/3:ℝ) * logBudget n ^ 2) := by
      have h1 := (height_bound hn).2.1
      have h2 := width_upper hn
      gcongr
    _ = 8192 * (n:ℝ)^(43/48:ℝ) * logBudget n ^ 2 := by
      rw [show (43:ℝ)/48 = 9/16+1/3 by norm_num, Real.rpow_add hn0]
      ring
    _ ≤ _ := by simpa only [pow_zero,mul_one,one_mul] using h

theorem energy_power {n : ℕ} (hn : 1 < n) :
    energyBound n ≤ 52000000 * (n:ℝ)^(19/24:ℝ) * logBudget n ^ 7 := by
  have hn1 : (1:ℝ) ≤ n := by exact_mod_cast hn.le
  have hn0 : (0:ℝ) < n := by linarith
  have hL := one_le_logBudget n
  have hL0 := zero_le_one.trans hL
  have hu := (smallU hn).1
  have huN : U n ≤ n := by
    obtain ⟨_,h1,h2,h3⟩ := smallU hn
    exact h1.trans (h2.trans h3)
  have hu1 : (1:ℝ) ≤ U n := by exact_mod_cast hu
  have hlog : 1 + Real.log (U n : ℝ) ≤ logBudget n := by
    unfold logBudget
    exact add_le_add le_rfl (Real.log_le_log (by linarith) (by
      linarith [show (U n : ℝ) ≤ n by exact_mod_cast huN]))
  have hlog0 : 0 ≤ 1 + Real.log (U n : ℝ) := by linarith [Real.log_nonneg hu1]
  have hU2 : (U n : ℝ)^2 ≤ (n:ℝ)^(19/24:ℝ) := by
    apply (pow_le_pow_left₀ (Nat.cast_nonneg _) (U_le n) 2).trans
    rw [← Real.rpow_natCast, ← Real.rpow_mul hn0.le]
    exact Real.rpow_le_rpow_of_exponent_le hn1 (by norm_num)
  have hr : (rad n)⁻¹ ≤ (n:ℝ)^(19/24:ℝ) := by
    rw [rad,inv_inv]
    exact Real.rpow_le_rpow_of_exponent_le hn1 (by norm_num)
  have hM := (height_bound hn).2.1
  have hQ := Q_le n
  have hH := width_upper hn
  have hrad : 0 ≤ (rad n)⁻¹ := by rw [rad,inv_inv]; positivity
  have hlarge : 4 * (cutoffB n : ℝ) * cutoffH n / (n:ℝ) * block n ^ 2 ≤
      51380224 * (n:ℝ)^(19/24:ℝ) * logBudget n ^ 7 := by
    unfold block
    calc
      _ ≤ 4 * (n : ℝ)^(1/3:ℝ) * (4096 * (n : ℝ)^(1/3:ℝ) * logBudget n ^ 2) /
          (n:ℝ) * (56 * (n:ℝ)^(9/16:ℝ) * logBudget n ^ 2) ^ 2 := by gcongr
      _ = 51380224 * (n:ℝ)^(19/24:ℝ) * logBudget n ^ 6 := by
        have hex : (n:ℝ)^(19/24:ℝ) * (n:ℝ) =
            ((n:ℝ)^(1/3:ℝ))^2 * ((n:ℝ)^(9/16:ℝ))^2 := by
          rw [← Real.rpow_add_one hn0.ne', ← Real.rpow_natCast, ← Real.rpow_mul hn0.le,
            ← Real.rpow_natCast, ← Real.rpow_mul hn0.le, ← Real.rpow_add hn0]
          norm_num
        field_simp
        linarith only [hex]
      _ ≤ _ := mul_le_mul_of_nonneg_left (pow_le_pow_right₀ hL (by decide)) (by positivity)
  have hsmall : (U n : ℝ)^2 * logBudget n ^ 2 +
      (rad n)⁻¹ * (1 + Real.log (U n : ℝ)) ^ 3 ≤
        2 * (n:ℝ)^(19/24:ℝ) * logBudget n ^ 3 := by
    rw [mul_assoc, two_mul]
    exact add_le_add (mul_le_mul hU2 (pow_le_pow_right₀ hL (by decide)) (by positivity) (by positivity))
      (mul_le_mul hr (pow_le_pow_left₀ hlog0 hlog _) (by positivity) (by positivity))
  unfold energyBound
  apply (add_le_add hlarge (mul_le_mul_of_nonneg_left
    (mul_le_mul_of_nonneg_left hsmall (by norm_num : (0:ℝ) ≤ 128)) (by positivity : 0 ≤ logBudget n ^ 4))).trans
  linarith only [show 0 ≤ (n:ℝ)^(19/24:ℝ) * logBudget n^7 by positivity]

#print axioms width_eventually
#print axioms energy_power
end GoldbachCollab.MajorBridge
end
