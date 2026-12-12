import CentreRange

/-! The two frozen tasks have the same truth value under one classical input. -/
open Finset MeasureTheory Filter
open scoped Classical
open GoldbachB13Mid GoldbachCollab.Moments.A19
open B13BilateralVaughanReductionProof
open DyadicMixedB4Scale DyadicMixedB4PairIntegral DyadicMixedB4EnergyTail
open DyadicMixedB4ArcCenters DyadicMixedB4Fourier DyadicMixedB4ArcDecomposition
open DyadicMixedB4YoungIntegral

noncomputable section
namespace GoldbachCollab.MajorBridge

theorem central_save (k n : ℕ) :
    eta (k+37) n * (2 * (n:ℝ)^2 * L n ^ 32) * L n ^ k ≤ 2 * (n:ℝ)^2 := by
  have hl := one_L n
  have hl0 := zero_lt_one.trans_le hl
  unfold eta
  rw [mul_assoc,inv_mul_le_iff₀ (by positivity)]
  calc
    _ = 2 * (n:ℝ)^2 * L n ^ (32+k) := by rw [pow_add]; ring
    _ ≤ 2 * (n:ℝ)^2 * L n ^ (k+37) :=
      mul_le_mul_of_nonneg_left (pow_le_pow_right₀ hl (by omega)) (by positivity)
    _ = _ := mul_comm ..

theorem moment_save (k : ℕ) (h : HarmonicMuAt (k+37)) :
    ∀ᶠ n : ℕ in atTop, secondMoment n * L n ^ k ≤ 4 * (n:ℝ)^2 := by
  obtain ⟨C,hC,divs⟩ := divisor_envelope_for_power 4096 (by decide)
  filter_upwards [eventually_ge_atTop 1,local_avg h,first_save k hC,last_save k hC]
    with n hn ha h1 h2
  have hn1 : (1:ℝ) ≤ n := by exact_mod_cast hn
  let T := C * (n:ℝ)^(1/4096:ℝ)
  have ht : 1 ≤ T := one_le_mul_of_one_le_of_one_le hC (Real.one_le_rpow hn1 (by norm_num))
  have hd : ∀ m ≤ n, tau m ≤ T := by simpa [tau,T] using divs n
  have hl := zero_le_one.trans (one_L n)
  apply (mul_le_mul_of_nonneg_right (moment_bound hn ha ht hd) (by positivity)).trans
  rw [add_mul,add_mul]
  exact (add_le_add h1 (add_le_add (central_save k n) h2)).trans_eq (by ring)

theorem bilinear_save_at (J : ℕ) (h : HarmonicMuAt (2*J+3+37)) :
    ∀ᶠ n : ℕ in atTop, |bilinear n| * L n ^ J ≤ 2 * n := by
  filter_upwards [eventually_ge_atTop 1,moment_save (2*J+3) h] with n hn hm
  have hl := zero_le_one.trans (one_L n)
  apply (sq_le_sq₀ (by positivity) (by positivity)).mp
  rw [mul_pow,sq_abs]
  apply (mul_le_mul_of_nonneg_right (cauchy_moment hn) (by positivity)).trans
  rw [show L n ^ 3 * secondMoment n * (L n ^ J)^2 = secondMoment n * L n^(2*J+3) by
    rw [pow_add,mul_comm 2 J,pow_mul]; ring]
  exact hm.trans_eq (by ring)

theorem bilinear_save (h : HarmonicMu) :
    ∀ᶠ n : ℕ in atTop, |bilinear n| * L n ^ 4 ≤ 2 * n :=
  bilinear_save_at 4 h

theorem centre_save_at (J : ℕ) (h : HarmonicMuAt (2*(J+2)+3+37)) :
    ∀ᶠ n : ℕ in atTop, ‖H n * centre n‖ * L n ^ J ≤ 2 * n := by
  filter_upwards [eventually_ge_atTop 2,bilinear_save_at (J+2) h] with n hn hh
  rw [norm_mul,show centre n = (bilinear n : ℂ) from (bilinear_eq n).symm,Complex.norm_real,
    Real.norm_eq_abs]
  apply (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right (H_bound hn)
    (abs_nonneg _)) (pow_nonneg (zero_le_one.trans (one_L n)) J)).trans
  change L n^2 * |bilinear n| * L n^J ≤ _
  exact (le_of_eq (by rw [pow_add]; ring : L n^2 * |bilinear n| * L n^J = |bilinear n| * L n^(J+2))).trans hh

theorem centre_save (h : HarmonicMu) :
    ∀ᶠ n : ℕ in atTop, ‖H n * centre n‖ * L n ^ 2 ≤ 2 * n :=
  centre_save_at 2 h

theorem centre_small (h : HarmonicMu) : smallOnEven (fun n => H n * centre n) := by
  intro ε he
  have hlim : Tendsto (fun n : ℕ => Real.log (n:ℝ)) atTop atTop :=
    Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  obtain ⟨N,hN⟩ := eventually_atTop.mp ((eventually_ge_atTop 1).and
    ((centre_save h).and (hlim.eventually (eventually_ge_atTop (2/ε)))))
  refine ⟨N,fun n hn _ => (Complex.abs_re_le_norm _).trans ?_⟩
  obtain ⟨hp,hb,hlog⟩ := hN n hn
  have hl := one_L n
  have hl0 := zero_lt_one.trans_le hl
  have h2 : 2 ≤ L n ^ 2 * ε := by
    apply (div_le_iff₀ he).mp
    apply hlog.trans
    have hy : Real.log (n:ℝ) ≤ L n :=
      (Real.log_le_log (by exact_mod_cast hp : (0:ℝ)<n)
        (show (n:ℝ) ≤ (n:ℝ)+2 by linarith)).trans (by unfold L; linarith)
    exact hy.trans (by nlinarith)
  apply le_of_mul_le_mul_right _ (show 0 < L n^2 by positivity)
  exact hb.trans ((mul_le_mul_of_nonneg_right h2 (Nat.cast_nonneg n)).trans_eq (by ring))

theorem frozen_iff_a19f_of_harmonic (h : HarmonicMu) :
    receiptStatement ↔ target := frozen_iff_a19f (centre_small h)

theorem frozen_iff_primeRow_of_harmonic (h : HarmonicMu)
    (hs : smallOnEven (aggregate small)) (hm : smallOnEven (aggregate middle)) :
    receiptStatement ↔ smallOnEven (aggregate primeRow) :=
  frozen_iff_primeRow (centre_small h) hs hm

#print axioms centre_save
#print axioms frozen_iff_a19f_of_harmonic
#print axioms frozen_iff_primeRow_of_harmonic

end GoldbachCollab.MajorBridge
end
