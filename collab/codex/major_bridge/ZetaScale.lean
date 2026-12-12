import ZetaLower

/-! The auxiliary Euler cutoff and elementary separation of growth rates. -/
open Finset Filter
open scoped Classical Topology
noncomputable section
namespace GoldbachCollab.MajorBridge

/-- Auxiliary exponents for a requested saving of J logarithms. -/
def cutDegree (J : ℕ) := 12*J + 836
def orderK (J : ℕ) := 4*J + 108
def meshDegree (J : ℕ) := 3*J + 49
def resDegree (J : ℕ) := J + 9
def freqDegree (J : ℕ) := meshDegree J + 1
def minOrder (J : ℕ) := meshDegree J + 1 + resDegree J

variable (J : ℕ)

def zCap (T : ℝ) := ⌊T^(cutDegree J)⌋₊
def sizeR (T : ℝ) := zHeight (zCap J T)

theorem floor_envelope {x : ℝ} (h : 1 ≤ x) :
    1 ≤ ⌊x⌋₊ ∧ x ≤ 2 * (⌊x⌋₊:ℝ) ∧ (⌊x⌋₊:ℝ) ≤ x := by
  have h1 : 1 ≤ ⌊x⌋₊ := Nat.le_floor h
  have h2 : (1:ℝ) ≤ ⌊x⌋₊ := by exact_mod_cast h1
  exact ⟨h1,by linarith [Nat.lt_floor_add_one x],Nat.floor_le (zero_le_one.trans h)⟩

theorem large_cap {T : ℝ} (h : 2 ≤ T) :
    1 ≤ zCap J T ∧ T^(cutDegree J) ≤ 2 * (zCap J T:ℝ) ∧ (zCap J T:ℝ) ≤ T^(cutDegree J) := by
  have hp : 1 ≤ T^(cutDegree J) := one_le_pow₀ (show 1 ≤ T by linarith)
  unfold zCap
  exact floor_envelope hp

theorem large_R (A : ℝ) : ∀ᶠ T : ℝ in atTop, A ≤ sizeR J T := by
  filter_upwards [eventually_ge_atTop (2:ℝ),Real.tendsto_log_atTop.eventually
    (eventually_ge_atTop A)] with T ht h
  have ht1 : 1 ≤ T := by linarith
  have h1 : T ≤ zCap J T := by
    have h2 : T^2 ≤ T^(cutDegree J) := pow_le_pow_right₀ ht1 (by unfold cutDegree; omega)
    nlinarith [(large_cap J ht).2.1]
  unfold sizeR zHeight
  exact h.trans ((Real.log_le_log (by linarith : 0<T) h1).trans (le_add_of_nonneg_left zero_le_one))

theorem log_dominated (k : ℕ) (C : ℝ) :
    ∀ᶠ T : ℝ in atTop, C * Real.log T ^ k ≤ T := by
  filter_upwards [eventually_ge_atTop (2:ℝ),Real.tendsto_log_atTop.eventually
    (eventually_ge_atTop (C * (k+1).factorial))] with T ht h
  have hx := Real.log_pos (by linarith : 1<T)
  have hh := Real.pow_div_factorial_le_exp _ hx.le (k+1)
  rw [Real.exp_log (by linarith : 0<T),div_le_iff₀ (by positivity)] at hh
  apply le_of_mul_le_mul_right _ (show (0:ℝ) < (k+1).factorial by positivity)
  apply le_trans _ hh
  rw [pow_succ,mul_right_comm]
  exact (le_of_eq (mul_comm ..)).trans (mul_le_mul_of_nonneg_left h (pow_nonneg hx.le _))

theorem power_R (k : ℕ) (C : ℝ) (hc : 0 ≤ C) :
    ∀ᶠ T : ℝ in atTop, C * sizeR J T ^ k ≤ T := by
  filter_upwards [eventually_ge_atTop (2:ℝ),Real.tendsto_log_atTop.eventually
    (eventually_ge_atTop 1),log_dominated k (C * ((cutDegree J:ℝ)+1)^k)]
    with T ht hl hh
  obtain ⟨hm,_,hu⟩ := large_cap J ht
  have hub : sizeR J T ≤ ((cutDegree J:ℝ)+1) * Real.log T := by
    have h := Real.log_le_log (show (0:ℝ)<zCap J T by exact_mod_cast hm) hu
    rw [Real.log_pow] at h
    unfold sizeR zHeight
    linarith only [h,hl]
  apply (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (zero_le_one.trans (height_pos hm)) hub k) hc).trans
  rw [mul_pow,←mul_assoc]
  exact hh

theorem step_point {i : ℕ} : ∀ᶠ T : ℝ in atTop,
    0 < ((i:ℝ)+1)/T ∧ ((i:ℝ)+1)/T ≤ zShift (zCap J T) := by
  filter_upwards [eventually_ge_atTop (2:ℝ),power_R J 32 ((i:ℝ)+1) (by positivity)]
    with T ht h
  have hr0 := zero_lt_one.trans_le (height_pos (large_cap J ht).1)
  refine ⟨by positivity,?_⟩
  rw [zShift,← one_div,div_le_div_iff₀ (by positivity) (pow_pos hr0 _),one_mul]
  exact h

theorem height_aux {t x r : ℝ} (ht : |t| ≤ x) (hx : 1 ≤ x) (hr : 0 ≤ r) :
    2 * (2 * (1 + 2 * |t|) * r) ≤ x * (12 * r) := by
  rw [←mul_assoc,←mul_assoc x]
  exact mul_le_mul_of_nonneg_right (by linarith) hr

theorem step_height : ∀ᶠ T : ℝ in atTop, ∀ t : ℝ, |t| ≤ T^(freqDegree J) →
    2*(1+2*|t|)/(zCap J T:ℝ) ≤ zShift (zCap J T) := by
  filter_upwards [eventually_ge_atTop (2:ℝ),power_R J 32 12 (by norm_num)] with T ht h t ht'
  obtain ⟨hm,hl,_⟩ := large_cap J ht
  have hm0 : (0:ℝ) < zCap J T := by exact_mod_cast hm
  have hr0 := zero_lt_one.trans_le (height_pos hm)
  have ht1 : 1 ≤ T := by linarith
  have hh : 1 ≤ T^(freqDegree J) := one_le_pow₀ ht1
  rw [zShift,←one_div,div_le_div_iff₀ hm0 (pow_pos hr0 _),one_mul]
  apply le_of_mul_le_mul_left _ (by norm_num : (0:ℝ)<2)
  apply le_trans _ hl
  calc
    _ ≤ T^(freqDegree J) * (12 * sizeR J T ^ 32) := height_aux ht' hh (pow_pos hr0 _).le
    _ ≤ _ := (mul_le_mul_of_nonneg_left h (by positivity)).trans (by
      rw [← pow_succ]; exact pow_le_pow_right₀ ht1 (by unfold cutDegree freqDegree meshDegree; omega))

end GoldbachCollab.MajorBridge
end
