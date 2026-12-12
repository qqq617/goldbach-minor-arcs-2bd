import CentreFinish
import MuSmooth

/-! Remove all coprimality and all parameters other than the summation limit
from the analytic input. -/
open Finset MeasureTheory Filter
open scoped Classical
open GoldbachB13Mid GoldbachCollab.Moments.A19
open B13BilateralVaughanReductionProof
open DyadicMixedB4Scale DyadicMixedB4PairIntegral DyadicMixedB4EnergyTail
open DyadicMixedB4ArcCenters DyadicMixedB4Fourier DyadicMixedB4ArcDecomposition
open DyadicMixedB4YoungIntegral

noncomputable section
namespace GoldbachCollab.MajorBridge

theorem log_modulus {n D : ℕ} (hn : 2 ≤ n) (hd : 1 ≤ D) (hD : D ≤ n) :
    Real.log (modulusPower n D) ≤ 5 * L n ^ 2 := by
  have hl := one_L n
  have h0 : (Nat.log 2 n:ℝ) ≤ 4 * L n :=
    (Nat.cast_le.mpr (Nat.log_mono_right (by omega : n ≤ n+2))).trans
      ((log2_le_four_log n hn).trans (mul_le_mul_of_nonneg_left
        (DyadicMixedB4TailScale.log_le_logBudget (by omega : 0 < n) le_rfl) (by norm_num : (0:ℝ) ≤ 4)))
  rw [modulusPower,Nat.cast_pow,Real.log_pow,Nat.cast_add,Nat.cast_one]
  apply (mul_le_mul (show (Nat.log 2 n:ℝ)+1 ≤ 5*L n by linarith)
    (show Real.log D ≤ L n from DyadicMixedB4TailScale.log_le_logBudget hd hD)
      (log_nonneg_nat D) (by positivity)).trans
  exact le_of_eq (by ring)

theorem log_ratio {n y h : ℕ} (hn : 1 ≤ n) (hy : (n:ℝ)^(1/40:ℝ) ≤ y)
    (hh : h ∈ Icc 1 y) :
    L n ≤ 40 * (Real.log h + L (y/h)) := by
  have hn1 : (1:ℝ) ≤ n := by exact_mod_cast hn
  have hp : (0:ℝ) < n := zero_lt_one.trans_le hn1
  have hh0 := (mem_Icc.mp hh).1
  have hh1 : (0:ℝ) < h := by exact_mod_cast hh0
  have hlog := Real.log_le_log (Real.rpow_pos_of_pos hp _) hy
  rw [Real.log_rpow hp] at hlog
  have hy1 : (y:ℝ) ≤ (h:ℝ) * (((y/h:ℕ):ℝ)+2) := by
    have hr : y ≤ h*(y/h+2) := by
      have ha := Nat.mod_add_div y h
      have hb := Nat.mod_lt y hh0
      rw [Nat.mul_add]
      omega
    exact_mod_cast hr
  have hlog1 := Real.log_le_log ((Real.rpow_pos_of_pos hp _).trans_le hy) hy1
  rw [Real.log_mul hh1.ne' (by positivity)] at hlog1
  have hx := Real.log_le_log (show (0:ℝ)<(n:ℝ)+2 by positivity)
    (show (n:ℝ)+2 ≤ 3 * n by linarith)
  rw [Real.log_mul (by norm_num) hp.ne'] at hx
  unfold L
  linarith [Real.log_le_sub_one_of_pos (by norm_num : (0:ℝ)<3)]

theorem weighted_plain (J : ℕ) {n y h : ℕ} (hn : 1 ≤ n) (hy : (n:ℝ)^(1/40:ℝ) ≤ y)
    (hh : h ∈ Icc 1 y) {K : ℝ}
    (hk : ∀ t : ℕ, 1 ≤ t → |plainMu t| * L t ^ J ≤ K) :
    |(h:ℝ)⁻¹ * plainMu (y/h)| * L n ^ J ≤
      ((40:ℝ)^J * 2^J * K) * (logWt J h + logWt 0 h) := by
  have hq := Nat.div_pos (mem_Icc.mp hh).2 (mem_Icc.mp hh).1
  have hx := hk _ hq
  have hp : |plainMu (y/h)| ≤ K :=
    (le_mul_of_one_le_right (abs_nonneg _) (show 1 ≤ L (y/h)^J from one_le_pow₀ (one_L _))).trans hx
  have hlog := log_nonneg_nat h
  have h1 := pow_le_pow_left₀ (zero_le_one.trans (one_L n)) (log_ratio hn hy hh) J
  rw [mul_pow] at h1
  have h2 := h1.trans (mul_le_mul_of_nonneg_left (powers_sum hlog
    (zero_le_one.trans (one_L (y/h))) J) (by positivity))
  have h3 : |plainMu (y/h)| * (Real.log (h:ℝ)^J + L (y/h)^J) ≤
      K * (Real.log (h:ℝ)^J + 1) := by
    rw [mul_add,mul_add,mul_one]
    exact add_le_add (mul_le_mul_of_nonneg_right hp (by positivity)) hx
  rw [abs_mul, abs_of_nonneg (inv_nonneg.mpr (Nat.cast_nonneg (α:=ℝ) h))]
  apply (mul_le_mul_of_nonneg_left h2 (by positivity)).trans
  calc
    _ = (h:ℝ)⁻¹ * (40^J * 2^J) *
        (|plainMu (y/h)| * (Real.log (h:ℝ)^J + L (y/h)^J)) := by ring
    _ ≤ _ := by
      apply (mul_le_mul_of_nonneg_left h3 (by positivity)).trans
      unfold logWt
      simp only [pow_zero,div_eq_mul_inv]
      exact le_of_eq (by ring)

theorem smooth_double (j : ℕ) {n F : ℕ} (hn : 1 ≤ n) {C : ℝ}
    (hc : (∑ d ∈ smoothDiv F n, logWt (2*j) d) ≤ C * L n * (scale n ^ 2)^(2*j)) :
    (∑ d ∈ smoothDiv F n, (logWt (2*j) d + logWt 0 d)) ≤ (C+1) * L n ^ (j+1) := by
  have hp : (scale n ^ 2)^(2*j) = L n^j := by
    rw [pow_mul,← pow_mul (scale n) 2 2,show 2*2=4 by decide,scale_four]
  rw [hp] at hc
  rw [sum_add_distrib]
  apply (add_le_add hc ((smooth_harm hn F).trans
    (show L n ≤ L n^(j+1) by simpa using
      (pow_le_pow_right₀ (one_L n) (by omega : 1 ≤ j+1))))).trans
  exact le_of_eq (by rw [pow_succ]; ring)

set_option maxRecDepth 4096 in
theorem harmonic_at_of_plain (J : ℕ) (h : PlainEstimateAt (2*(J+2))) : HarmonicMuAt J := by
  obtain ⟨K,hK,hk⟩ := h
  obtain ⟨C,hC,hc⟩ := smooth_moment (2*(J+2))
  let A := (40:ℝ)^(2*(J+2)) * 2^(2*(J+2)) * K
  have ha : 0 ≤ A := by unfold A; positivity
  have hlim : Tendsto (fun n : ℕ => Real.log (n:ℝ)) atTop atTop :=
    Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  filter_upwards [eventually_ge_atTop 2,hlim.eventually (eventually_ge_atTop (A*(C+1)))]
    with n hn hl D y hd hD hy hy'
  have hn1 : 1 ≤ n := by omega
  have hl0 := zero_lt_one.trans_le (one_L n)
  have hl' : A*(C+1) ≤ L n := hl.trans (DyadicMixedB4TailScale.log_le_logBudget hn1 le_rfl)
  let F := modulusPower n D
  have hf : 0 < F := pow_pos hd _
  have hsub : smoothDiv F y ⊆ smoothDiv F n :=
    filter_subset_filter _ (Icc_subset_Icc_right hy')
  have hw := smooth_double (J+2) hn1 (hc n F hn1 hf (log_modulus hn hd hD))
  rw [convolution_eq hy' D]
  have hpow : 0 < L n ^ (2*(J+2)) := pow_pos hl0 _
  refine le_of_mul_le_mul_right ?_ hpow
  apply (mul_le_mul_of_nonneg_right (abs_sum_le_sum_abs ..) hpow.le).trans
  rw [sum_mul]
  apply (sum_le_sum (fun d hd => weighted_plain (2*(J+2)) hn1 hy (mem_filter.mp hd).1 hk)).trans
  rw [←mul_sum]
  apply (mul_le_mul_of_nonneg_left ((sum_le_sum_of_subset_of_nonneg hsub
    (fun _ _ _ => add_nonneg (logWt_nonneg (2*(J+2)) _) (logWt_nonneg 0 _))).trans hw) ha).trans
  rw [←mul_assoc]
  apply (mul_le_mul_of_nonneg_right hl' (pow_pos hl0 (J+2+1)).le).trans
  unfold eta
  rw [← div_eq_inv_mul,le_div_iff₀ (pow_pos hl0 J)]
  exact le_of_eq (by
    rw [←pow_succ',←pow_add, show J+2+1+1+J=2*(J+2) by omega])

theorem harmonic_of_plain (h : PlainEstimate) : HarmonicMu :=
  harmonic_at_of_plain 48 h

theorem frozen_iff_a19f_of_plain (h : PlainEstimate) :
    receiptStatement ↔ target := frozen_iff_a19f_of_harmonic (harmonic_of_plain h)

#print axioms harmonic_of_plain
#print axioms frozen_iff_a19f_of_plain

end GoldbachCollab.MajorBridge
end
