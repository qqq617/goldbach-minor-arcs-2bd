import BridgePower

/-! The frozen minor arc estimate and the centred a19f sum. -/
open Finset MeasureTheory Filter
open scoped Classical
open GoldbachB13Mid GoldbachCollab.Moments.A19
open B13BilateralVaughanReductionProof
open DyadicMixedB4Scale DyadicMixedB4PairIntegral DyadicMixedB4EnergyTail
open DyadicMixedB4ArcCenters DyadicMixedB4Fourier DyadicMixedB4ArcDecomposition
open DyadicMixedB4YoungIntegral

noncomputable section
namespace GoldbachCollab.MajorBridge

def centred (n : ℕ) : ℂ := aggregate original n - H n * centre n

theorem F_mass {n : ℕ} (hn : 1 < n) {T : ℝ} (ht : 0 ≤ T)
    (hd : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T) :
    (∫ t in (0:ℝ)..1, ‖F n t‖^2) ≤ 2 * n * T ^ 4 * logBudget n ^ 2 := by
  have hL := zero_le_one.trans (one_le_logBudget n)
  rw [F,shiftedPolynomial_parseval]
  calc
    _ ≤ ∑ _ ∈ range (n+1), (T^2 * logBudget n)^2 := by
      refine sum_le_sum fun m hm => pow_le_pow_left₀ (norm_nonneg _) ?_ _
      by_cases h : m ∈ trim n
      · rw [maskedCoefficient, ite_eq_left h]
        exact norm_leftWeight_le (Nat.le_of_lt_succ (mem_range.mp hm)) ht hd
      · rw [maskedCoefficient,ite_eq_right h,norm_zero]
        positivity
    _ ≤ _ := by
      rw [sum_const,card_range,nsmul_eq_mul]
      push_cast
      calc
        _ ≤ 2 * (n:ℝ) * (T^2 * logBudget n)^2 :=
          mul_le_mul_of_nonneg_right (by linarith [show (1:ℝ) ≤ n by exact_mod_cast hn.le]) (sq_nonneg _)
        _ = _ := by ring

theorem power_margin {a b : ℕ} (hab : a + b ≤ 11) {K C : ℝ} (hk : 0 ≤ K) (hc : 1 ≤ C) :
    ∀ᶠ n : ℕ in atTop, K * (n:ℝ)^(43/48:ℝ) * (C * (n:ℝ)^(1/4096:ℝ))^a *
      logBudget n ^ b ≤ (n:ℝ)^(9/10:ℝ) := by
  have hp : (43:ℝ)/48+1/10 + 1/4096 * ((a+b : ℕ):ℝ) < 1 := by
    linarith [show ((a+b : ℕ):ℝ) ≤ 11 by exact_mod_cast hab]
  have h := eventually_power_log_budget_at_exponent (by norm_num : (0:ℝ)<1/4096) hp hc hk
    (by norm_num : (0:ℝ)<1)
  filter_upwards [eventually_ge_atTop 1,h] with n hn hh
  have hn0 : (0:ℝ) < n := by exact_mod_cast hn
  apply le_of_mul_le_mul_right _ (Real.rpow_pos_of_pos hn0 (1/10:ℝ))
  rw [Real.rpow_add hn0,one_mul] at hh
  rw [← Real.rpow_add hn0,show (9:ℝ)/10+1/10=1 by norm_num,Real.rpow_one]
  convert hh using 1
  ring

theorem energy_scale :
    ∀ᶠ n : ℕ in atTop, ∃ s : ℝ, 0 < s ∧
      (1/2 : ℝ) * (s * (∫ t in (0:ℝ)..1, ‖F n t‖^2) + s⁻¹ * energyBound n) ≤
        (n:ℝ)^(9/10:ℝ) := by
  obtain ⟨C,hC,divs⟩ := divisor_envelope_for_power 4096 (by decide)
  have h1 := power_margin (a:=4) (b:=2) (by decide) (by norm_num : (0:ℝ) ≤ 2) hC
  have h2 := power_margin (a:=0) (b:=7) (by decide) (by norm_num : (0:ℝ) ≤ 52000000) hC
  filter_upwards [eventually_ge_atTop 2,h1,h2] with n hn ha hb
  have hn0 : (0:ℝ) < n := by exact_mod_cast (show 0<n by omega)
  let s := (n:ℝ)^(-(5/48):ℝ)
  let T := C * (n:ℝ)^(1/4096:ℝ)
  have ht : 0 ≤ T := mul_nonneg (zero_le_one.trans hC) (by positivity)
  have hd : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T := by
    simpa [T] using divs n
  have hs : 0 < s := Real.rpow_pos_of_pos hn0 _
  have hfm : s * (∫ t in (0:ℝ)..1, ‖F n t‖^2) ≤ (n:ℝ)^(9/10:ℝ) := by
    apply (mul_le_mul_of_nonneg_left (F_mass hn ht hd) hs.le).trans
    apply le_trans _ ha
    have hx : s * (n:ℝ) = (n:ℝ)^(43/48:ℝ) := by
      rw [show s = (n:ℝ)^(-(5/48):ℝ) from rfl, ← Real.rpow_add_one hn0.ne']
      norm_num
    rw [← hx]
    exact le_of_eq (by unfold T; ring)
  have hem : s⁻¹ * energyBound n ≤ (n:ℝ)^(9/10:ℝ) := by
    apply (mul_le_mul_of_nonneg_left (energy_power hn) (inv_nonneg.mpr hs.le)).trans
    apply le_trans _ hb
    have hx : s⁻¹ * (n:ℝ)^(19/24:ℝ) = (n:ℝ)^(43/48:ℝ) := by
      unfold s
      rw [Real.rpow_neg hn0.le,inv_inv, ← Real.rpow_add hn0]
      norm_num
    rw [← hx]
    exact le_of_eq (by ring)
  exact ⟨s,hs,by linarith only [hfm,hem]⟩

theorem major_error :
    ∀ᶠ n : ℕ in atTop, ‖majInt n - H n * centre n‖ ≤ (n:ℝ)^(9/10:ℝ) := by
  filter_upwards [eventually_ge_atTop 2,width_eventually,energy_scale] with n hn hw hscale
  obtain ⟨s,hs,hbound⟩ := hscale
  have he := E_energy hn hw (width_lower hn)
  have h := norm_indicator_product_le hs MeasurableSet.univ (continuous_F n).measurable
    (E_meas n) (((continuous_F n).norm.pow 2).intervalIntegrable 0 1) he.1
  simp only [Set.indicator_univ] at h
  rw [← E_correlation hn]
  exact h.trans ((mul_le_mul_of_nonneg_left (add_le_add le_rfl
    (mul_le_mul_of_nonneg_left he.2 (by positivity))) (by norm_num)).trans hbound)

/-- No number-theoretic hypothesis, for all sufficiently large natural n. -/
theorem minor_error :
    ∀ᶠ n : ℕ in atTop, ‖originalIntegral n - centred n‖ ≤ (n:ℝ)^(9/10:ℝ) := by
  filter_upwards [eventually_ge_atTop 2, major_error] with n hn h
  rw [centred, ← exact_arc_split hn, show originalIntegral n -
      (originalIntegral n + majInt n - H n * centre n) = -(majInt n - H n * centre n) by ring,
      norm_neg]
  exact h

theorem small_sub {f g : ℕ → ℂ} (hf : smallOnEven f) (hg : smallOnEven g) :
    smallOnEven (fun n => f n - g n) := by
  intro ε hε
  obtain ⟨N,hN⟩ := hf (ε/2) (by linarith)
  obtain ⟨M,hM⟩ := hg (ε/2) (by linarith)
  refine ⟨max N M, fun n hn he => ?_⟩
  rw [Complex.sub_re]
  exact (abs_sub ..).trans (by linarith [hN n (le_of_max_le_left hn) he,hM n (le_of_max_le_right hn) he])

theorem difference_small :
    smallOnEven (fun n => originalIntegral n - centred n) := by
  intro ε hε
  have lim := eventually_power_log_budget_at_exponent (p:=9/10) (a:=0) (b:=0) (t:=1/2)
    (by norm_num) (by norm_num) (D:=1) le_rfl (K:=1) (by norm_num) hε
  obtain ⟨N,hN⟩ := eventually_atTop.mp (minor_error.and lim)
  refine ⟨N,fun n hn _ => ?_⟩
  exact (Complex.abs_re_le_norm _).trans
    ((hN n hn).1.trans (by simpa using (hN n hn).2))

theorem frozen_iff_centred : receiptStatement ↔ smallOnEven centred := by
  change smallOnEven originalIntegral ↔ _
  constructor
  · intro h
    simpa only [sub_sub_cancel] using small_sub h difference_small
  · intro h
    simpa only [sub_add_cancel] using small_add difference_small h

/-- The centre is discharged unconditionally in BridgeFinal.lean. -/
theorem frozen_iff_a19f (h : smallOnEven (fun n => H n * centre n)) :
    receiptStatement ↔ target := by
  rw [frozen_iff_centred, target_def]
  unfold centred
  constructor
  · intro hc
    simpa only [sub_add_cancel] using small_add hc h
  · intro ht
    exact small_sub ht h

theorem frozen_iff_primeRow
    (h : smallOnEven (fun n => H n * centre n))
    (hs : smallOnEven (aggregate small))
    (hm : smallOnEven (aggregate middle)) :
    receiptStatement ↔ smallOnEven (aggregate primeRow) :=
  (frozen_iff_a19f h).trans (reduce_to_primes hs hm)

#print axioms major_error
#print axioms minor_error
#print axioms frozen_iff_centred
#print axioms frozen_iff_a19f
#print axioms frozen_iff_primeRow
end GoldbachCollab.MajorBridge
end
