import LowGrowth

/-! A common divisor envelope, and a single cutoff above every fixed sub-square-root power. -/

noncomputable section
open Finset Filter Topology
open B13BilateralVaughanReductionProof DyadicMixedB4EnergyTail
open scoped Classical
namespace GoldbachB13Mid

def divisorMaximum (n : ℕ) : ℝ :=
  ↑(max 1 ((range (n+1)).sup fun m => m.divisors.card) : ℕ)

def modulusLoss (n : ℕ) : ℝ := divisorMaximum n ^ 6 * logBudget n ^ 7

def movingCap (n : ℕ) : ℕ :=
  max (longPrimeShiftRemoteModulusCap n) ⌊Real.sqrt n / modulusLoss n⌋₊

namespace Low

theorem max_one (n : ℕ) : 1 ≤ divisorMaximum n := by
  unfold divisorMaximum
  exact_mod_cast le_max_left (1 : ℕ) _

theorem max_div (n m : ℕ) (hm : m ≤ n) : (m.divisors.card : ℝ) ≤ divisorMaximum n := by
  unfold divisorMaximum
  exact_mod_cast (Finset.le_sup (f := fun x : ℕ => x.divisors.card)
    (mem_range.mpr (Nat.lt_succ_of_le hm))).trans (le_max_right ..)

theorem divisorMaximum_le {n : ℕ} {T : ℝ} (hT : 1 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T) :
    divisorMaximum n ≤ T := by
  have ht := zero_le_one.trans hT
  unfold divisorMaximum
  refine (Nat.cast_le.mpr (max_le (Nat.le_floor (by simpa using hT)) ?_)).trans (Nat.floor_le ht)
  exact Finset.sup_le_iff.mpr fun i hi => Nat.le_floor (hDiv i (Nat.le_of_lt_succ (mem_range.mp hi)))

theorem loss_one (n : ℕ) : 1 ≤ modulusLoss n :=
  one_le_mul_of_one_le_of_one_le (one_le_pow₀ (max_one n)) (one_le_pow₀ (one_le_logBudget n))

theorem loss_small {δ : ℝ} (hδ : 0 < δ) (A : ℝ) (hA : 0 ≤ A) :
    ∀ᶠ n : ℕ in atTop, A * modulusLoss n ≤ (n : ℝ)^δ := by
  obtain ⟨k, hk⟩ := exists_nat_gt (13 / δ)
  have hkR : (0 : ℝ) < k := lt_trans (by positivity) hk
  have hk0 : 0 < k := by exact_mod_cast hkR
  have hK : 1 - δ + (1/(k : ℝ)) * ((6+7 : ℕ) : ℝ) < 1 := by
    have h := (div_lt_iff₀ hδ).mp hk
    have h' : 13 / (k : ℝ) < δ := (div_lt_iff₀ hkR).mpr (by linarith)
    norm_num
    rw [div_eq_mul_inv] at h'
    linarith only [h']
  obtain ⟨D,hD,hDiv⟩ := divisor_envelope_for_power k hk0
  have hf := eventually_power_log_budget_at_exponent (by positivity) hK hD hA
    (show (0 : ℝ) < 1 from zero_lt_one)
  filter_upwards [eventually_ge_atTop (1 : ℕ), hf] with n hn h
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have hp := zero_lt_one.trans_le hnR
  have hT := divisorMaximum_le (one_le_mul_of_one_le_of_one_le hD (Real.one_le_rpow hnR
    (by positivity : 0 ≤ 1 / (k : ℝ)))) (hDiv n)
  have hT0 := zero_le_one.trans (max_one n)
  have hL0 := zero_le_one.trans (one_le_logBudget n)
  apply (mul_le_mul_iff_right₀ (Real.rpow_pos_of_pos hp (1-δ))).mp
  calc
    _ = A * (n : ℝ)^(1-δ) * (divisorMaximum n)^6 * (logBudget n)^7 := by unfold modulusLoss; ring
    _ ≤ A * (n : ℝ)^(1-δ) * (D * (n : ℝ)^(1/(k : ℝ)))^6 * (logBudget n)^7 := by gcongr
    _ ≤ 1 * (n : ℝ) := h
    _ = _ := by rw [← Real.rpow_add hp, sub_add_cancel, Real.rpow_one, one_mul]

theorem log_tends : Tendsto (fun n : ℕ => logBudget n) atTop atTop := by
  have h : Tendsto (fun n : ℕ => (n : ℝ) + 2) atTop atTop :=
    tendsto_atTop_mono (fun _ => le_add_of_nonneg_right (by norm_num : (0 : ℝ) ≤ 2))
      (tendsto_natCast_atTop_atTop (R := ℝ))
  exact tendsto_atTop_mono (fun _ => le_add_of_nonneg_left zero_le_one) (Real.tendsto_log_atTop.comp h)

theorem power_div_loss {n : ℕ} (hn : 1 ≤ n) {δ : ℝ} (hl : modulusLoss n ≤ (n : ℝ)^δ)
    (t : ℝ) : (n : ℝ)^(t-δ) ≤ (n : ℝ)^t / modulusLoss n := by
  have hp : (0 : ℝ) < n := by exact_mod_cast (show 0 < n by omega)
  rw [Real.rpow_sub hp]
  exact div_le_div_of_nonneg_left (by positivity) (zero_lt_one.trans_le (loss_one n)) hl

theorem old_le_moving (n : ℕ) : longPrimeShiftRemoteModulusCap n ≤ movingCap n :=
  le_max_left ..

theorem moving_le_sqrt {n : ℕ} (hn : 1 ≤ n) : movingCap n ≤ floorPow n (1/2 : ℝ) := by
  refine max_le_iff.mpr ⟨floorPow_mono hn (by norm_num), ?_⟩
  unfold floorPow
  rw [← Real.sqrt_eq_rpow]
  exact Nat.floor_mono (div_le_self (by positivity) (loss_one n))

theorem moving_eq {n : ℕ} (hn : 1 ≤ n) (hl : modulusLoss n ≤ (n : ℝ)^(1/1024 : ℝ)) :
    movingCap n = ⌊Real.sqrt n / modulusLoss n⌋₊ := by
  apply max_eq_right
  rw [Real.sqrt_eq_rpow]
  have h := power_div_loss hn hl (1/2)
  norm_num at h
  exact Nat.floor_mono h

end Low

theorem movingCap_dominates {δ : ℝ} (hδ : 0 < δ) :
    ∃ N : ℕ, ∀ n ≥ N, floorPow n (1/2-δ) ≤ movingCap n := by
  apply eventually_atTop.mp
  filter_upwards [eventually_ge_atTop (1 : ℕ), Low.loss_small hδ 1 zero_le_one] with n hn h
  rw [one_mul] at h
  have h1 := Low.power_div_loss hn h (1/2)
  rw [← Real.sqrt_eq_rpow] at h1
  exact (Nat.floor_mono h1).trans (le_max_right ..)

end GoldbachB13Mid
end
#print axioms GoldbachB13Mid.movingCap_dominates
