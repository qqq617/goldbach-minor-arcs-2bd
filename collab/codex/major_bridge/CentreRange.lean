import BridgeAll
import CentreTotal

/-! Check the exact floor windows in the harmonic estimate and in the two remainders. -/
open Finset MeasureTheory Filter
open scoped Classical
open GoldbachB13Mid GoldbachCollab.Moments.A19
open B13BilateralVaughanReductionProof
open DyadicMixedB4Scale DyadicMixedB4PairIntegral DyadicMixedB4EnergyTail
open DyadicMixedB4ArcCenters DyadicMixedB4Fourier DyadicMixedB4ArcDecomposition
open DyadicMixedB4YoungIntegral

noncomputable section
namespace GoldbachCollab.MajorBridge

theorem avg_lengths :
    ∀ᶠ n : ℕ in atTop, ∀ g : ℕ, 1 ≤ g → g ≤ Z n → (n:ℝ)^(1/40:ℝ) ≤ (U n / g : ℕ) := by
  have hlim : Tendsto (fun n : ℕ => (n:ℝ)^(1/160:ℝ)) atTop atTop :=
    (tendsto_rpow_atTop (by norm_num : (0:ℝ)<1/160)).comp tendsto_natCast_atTop_atTop
  filter_upwards [eventually_ge_atTop 1,hlim.eventually (eventually_ge_atTop 2)] with n hn h g hg hz
  have hn1 : (1:ℝ) ≤ n := by exact_mod_cast hn
  have hn0 : (0:ℝ) < n := zero_lt_one.trans_le hn1
  let x := (n:ℝ)^(1/40:ℝ)
  have hx : 1 ≤ x := Real.one_le_rpow hn1 (by norm_num)
  have hy : ((⌊x⌋₊+1 : ℕ):ℝ) ≤ 2*x := by
    push_cast
    linarith [Nat.floor_le (zero_le_one.trans hx)]
  have hgz : (g:ℝ) ≤ (n:ℝ)^(1/32:ℝ) := (Nat.cast_le.mpr hz).trans (Nat.floor_le (by positivity))
  have hd : (⌊x⌋₊+1)*g ≤ U n := by
    apply Nat.le_floor
    rw [Nat.cast_mul]
    apply (mul_le_mul hy hgz (Nat.cast_nonneg _) (by positivity)).trans
    apply (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right h (zero_le_one.trans hx))
      (by positivity)).trans
    unfold x
    rw [← Real.rpow_add hn0,← Real.rpow_add hn0]
    norm_num
  apply (Nat.lt_floor_add_one x).le.trans
  exact_mod_cast (Nat.le_div_iff_mul_le hg).mpr hd

theorem local_avg {J : ℕ} (h : HarmonicMuAt J) : ∀ᶠ n : ℕ in atTop, LocalAvg J n := by
  filter_upwards [eventually_ge_atTop 1,h,avg_lengths] with n hn hh hlen a ha e he g hg hz
  have hn1 : (1:ℝ) ≤ n := by exact_mod_cast hn
  have hd : a*e ≤ n := by
    have he' : (e:ℝ) ≤ (n:ℝ)^(1/16:ℝ) := (Nat.cast_le.mpr (mem_Icc.mp he).2).trans (U_le _)
    have h0 := mul_le_mul (aa_le ha) he' (Nat.cast_nonneg _) (by positivity)
    rw [← Real.rpow_add (zero_lt_one.trans_le hn1)] at h0
    exact_mod_cast h0.trans ((Real.rpow_le_rpow_of_exponent_le hn1
      (by norm_num : (1:ℝ)/4+1/16 ≤ 1)).trans_eq (Real.rpow_one _))
  exact hh _ _ (Nat.mul_pos (aa_pos ha) (mem_Icc.mp he).1) hd
    (hlen g (mem_Icc.mp (mem_filter.mp hg).1).1 hz) ((Nat.div_le_self ..).trans (U_bound hn))

/-- Only the true power loss matters, irrespective of the number of logarithms. -/
theorem power_log_any {p t : ℝ} {a b : ℕ} (hp : p + t * a < 1)
    {D K : ℝ} (hD : 1 ≤ D) (hK : 0 ≤ K) {e : ℝ} (he : 0 < e) :
    ∀ᶠ n : ℕ in atTop, K * (n : ℝ)^p * (D * (n : ℝ)^t)^a * L n^b ≤ e * (n : ℝ) := by
  let q := p + t * a
  have hq : q < 1 := hp
  let u := (1-q)/((b:ℝ)+1)
  have hu : 0 < u := div_pos (sub_pos.mpr hq) (by positivity)
  have hd := zero_le_one.trans hD
  have hh : q + u * ((0+b : ℕ) : ℝ) < 1 := by
    push_cast
    unfold u
    rw [div_mul_eq_mul_div,←lt_sub_iff_add_lt',div_lt_iff₀ (by positivity)]
    linarith only [hq]
  have h := eventually_power_log_budget_at_exponent hu hh (D:=1) le_rfl
    (K:=K * D^a) (by positivity) he
  filter_upwards [eventually_ge_atTop 1,h] with n hn h1
  have hn0 : (0:ℝ) < n := by exact_mod_cast hn
  apply le_trans _ h1
  rw [pow_zero,mul_one,show q = p+t*a from rfl,Real.rpow_add hn0,
    Real.rpow_mul_natCast hn0.le,mul_pow]
  unfold L logBudget
  exact le_of_eq (by ring)

theorem first_save (k : ℕ) {C : ℝ} (hc : 1 ≤ C) :
    ∀ᶠ n : ℕ in atTop, (X n:ℝ)^2 * (C * (n:ℝ)^(1/4096:ℝ))^2 * n * (U n:ℝ)^5 * L n ^ k
      ≤ (n:ℝ)^2 := by
  have lim := power_log_any (p:=13/16) (t:=1/4096)
    (a:=2) (b:=k) (by norm_num) hc (K:=1) (by norm_num) (e:=1) (by norm_num)
  filter_upwards [eventually_ge_atTop 1,lim] with n hn h
  have hn0 : (0:ℝ) < n := by exact_mod_cast hn
  have hL := zero_le_one.trans (one_L n)
  have hx : (X n:ℝ) ≤ (n:ℝ)^(1/4:ℝ) := Nat.floor_le (by positivity)
  have he : (X n:ℝ)^2 * (U n:ℝ)^5 ≤ (n:ℝ)^(13/16:ℝ) := by
    apply (mul_le_mul (pow_le_pow_left₀ (Nat.cast_nonneg _) hx 2)
      (pow_le_pow_left₀ (Nat.cast_nonneg _) (U_le n) 5) (by positivity) (by positivity)).trans
    rw [← Real.rpow_natCast,← Real.rpow_mul hn0.le,← Real.rpow_natCast,← Real.rpow_mul hn0.le,
      ← Real.rpow_add hn0]
    norm_num
  rw [one_mul,one_mul] at h
  rw [sq (n:ℝ)]
  apply le_trans _ (mul_le_mul_of_nonneg_right h hn0.le)
  apply le_trans _ (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_right he (sq_nonneg _)) (show 0 ≤ L n^k by positivity)) hn0.le)
  exact le_of_eq (by ring)

theorem last_save (k : ℕ) {C : ℝ} (hc : 1 ≤ C) :
    ∀ᶠ n : ℕ in atTop, let T := C * (n:ℝ)^(1/4096:ℝ); T^4 * L n * (2 * (n:ℝ)^2 * T^3 * L n / Z n) * L n^k ≤ (n:ℝ)^2 := by
  have lim := power_log_any (p:=31/32) (t:=1/4096)
    (a:=7) (b:=k+2) (by norm_num) hc (K:=4) (by norm_num) (e:=1) (by norm_num)
  filter_upwards [eventually_ge_atTop 1,lim] with n hn h
  have hn1 : (1:ℝ) ≤ n := by exact_mod_cast hn
  have hn0 := zero_lt_one.trans_le hn1
  let T := C * (n:ℝ)^(1/4096:ℝ)
  have h1 : 4*T^7 * L n^(k+2) ≤ (n:ℝ)^(1/32:ℝ) := by
    apply le_of_mul_le_mul_left _ (Real.rpow_pos_of_pos hn0 (31/32:ℝ))
    rw [← Real.rpow_add hn0, show (31:ℝ)/32+1/32=1 by norm_num, Real.rpow_one]
    rw [one_mul] at h
    apply le_trans _ h
    change _ ≤ 4*(n:ℝ)^(31/32:ℝ)*T^7*L n^(k+2)
    exact le_of_eq (by ring)
  have hz : (n:ℝ)^(1/32:ℝ)/2 ≤ Z n := floor_half_le (Real.one_le_rpow hn1 (by norm_num))
  have hzp : (0:ℝ) < Z n := by exact_mod_cast (z_bound hn).1
  have h2 : 2*T^7 * L n^(k+2) ≤ Z n := by linarith only [h1,hz]
  change T^4 * L n * (2 * (n:ℝ)^2 * T^3 * L n / Z n) * L n^k ≤ (n:ℝ)^2
  rw [← mul_div_assoc,div_mul_eq_mul_div,div_le_iff₀ hzp]
  apply le_trans _ (mul_le_mul_of_nonneg_left h2 (sq_nonneg (n:ℝ)))
  exact le_of_eq (by rw [pow_add]; ring)

end GoldbachCollab.MajorBridge
end
