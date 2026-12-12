import MarkedWindows

/-! Note 312. One weighted quadratic test for the centered mark sum. -/
noncomputable section
open GoldbachB13Mid GoldbachCollab.Moments.A19 Finset Filter
open scoped Classical
namespace GoldbachCollab.MajorBridge

def primePeak (A : ℕ) (S : Finset ℕ) (m : ℕ) : ℝ :=
  (Icc 0 A).sup' ⟨0,mem_Icc.mpr ⟨le_rfl,Nat.zero_le _⟩⟩ fun k =>
    ‖markPrefix A S m k‖

def peakMass (A : ℕ) (S : Finset ℕ) : ℝ :=
  ∑ m ∈ Icc 1 A, (m:ℝ) * primePeak A S m ^ 2

def longMass (A : ℕ) : ℝ :=
  ∑ m ∈ Icc 1 A, (m:ℝ) * ‖markPrefix A (longMarkSet A) m A‖ ^ 2

theorem primePeak_ge {A m : ℕ} {S : Finset ℕ} (hs : S ⊆ Icc 1 A) (k : ℕ) :
    ‖markPrefix A S m k‖ ≤ primePeak A S m := by
  have he : markPrefix A S m k = markPrefix A S m (min k A) := by
    unfold markPrefix
    refine sum_congr ?_ fun _ _ => rfl
    ext p
    rw [mem_filter, mem_filter, le_min_iff]
    exact ⟨fun h => ⟨h.1,h.2,(mem_Icc.mp (hs h.1)).2⟩,fun h => ⟨h.1,h.2.1⟩⟩
  rw [he]
  exact le_sup' (fun j => ‖markPrefix A S m j‖) (mem_Icc.mpr ⟨Nat.zero_le _,min_le_right _ _⟩)

theorem primePeak_nonneg (A : ℕ) (S : Finset ℕ) (m : ℕ) :
    0 ≤ primePeak A S m := by
  exact (norm_nonneg _).trans (le_sup' (fun k => ‖markPrefix A S m k‖)
    (mem_Icc.mpr ⟨le_rfl,Nat.zero_le _⟩ : 0 ∈ Icc 0 A))

theorem markSpan_le (A m w i : ℕ) :
    ‖markSpan A m w i‖ ≤ 2*primePeak A (shortMarkSet A) m := by
  unfold markSpan
  rw [two_mul]
  exact (norm_sub_le _ _).trans (add_le_add
    (primePeak_ge (filter_subset ..) _) (primePeak_ge (filter_subset ..) _))


theorem logLong_le {A v : ℕ} (hv : v ≤ A) : ‖logLong A v‖ ≤ L A := by
  unfold logLong
  split
  next h =>
    have hv1 : (1:ℝ) ≤ v := by exact_mod_cast h.2.1.pos
    rw [Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (Real.log_nonneg hv1)]
    exact (Real.log_le_log (zero_lt_one.trans_le hv1) (show (v:ℝ) ≤ (A:ℝ)+2 from
      (Nat.cast_le.mpr hv).trans (by linarith))).trans (by unfold L; linarith)
  next => simpa only [norm_zero] using zero_le_one.trans (one_L A)

theorem markFactor_le {A m : ℕ} (hm : m ≤ A) (w : ℕ) : ‖markFactor A m w‖ ≤ L A := by
  rw [markFactor, norm_div, Complex.norm_natCast]
  exact (div_le_self (norm_nonneg _) (by exact_mod_cast Nat.succ_pos _)).trans
    (logLong_le ((Nat.div_le_self ..).trans hm))

theorem mark_inner_le {A m w : ℕ} (hw : w ∈ m.divisors) :
    ‖∑ i ∈ markDivs A w, (ArithmeticFunction.moebius i : ℂ) * markSpan A m w i‖ ≤
      tau m * (2 * primePeak A (shortMarkSet A) m) := by
  have hc : (markDivs A w).card ≤ m.divisors.card :=
    card_le_card (fun _ h => Nat.mem_divisors.mpr ⟨dvd_trans (mem_filter.mp h).2
      (Nat.mem_divisors.mp hw).1, (Nat.mem_divisors.mp hw).2⟩)
  have hb (i : ℕ) : ‖(ArithmeticFunction.moebius i : ℂ)‖ ≤ (1:ℝ) := by
    have he : ((mob i : ℝ) : ℂ) = (ArithmeticFunction.moebius i : ℂ) := by simp [mob]
    rw [← he, Complex.norm_real, Real.norm_eq_abs]
    exact mob_le i
  have ht := primePeak_nonneg A (shortMarkSet A) m
  calc
    _ ≤ ∑ _i ∈ markDivs A w, 2 * primePeak A (shortMarkSet A) m := by
      refine (norm_sum_le _ _).trans (sum_le_sum fun i _ => ?_)
      rw [norm_mul]
      exact (mul_le_of_le_one_left (norm_nonneg _) (hb i)).trans (markSpan_le A m w i)
    _ ≤ _ := by
      rw [sum_const,nsmul_eq_mul]
      exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr hc) (by positivity)

theorem mark_pointwise {A m : ℕ} (hm : m ≤ A) :
    ‖∑ w ∈ m.divisors, markFactor A m w *
      ∑ i ∈ markDivs A w, (ArithmeticFunction.moebius i : ℂ) * markSpan A m w i‖ ≤
      2 * L A * (tau m ^ 2 * primePeak A (shortMarkSet A) m) := by
  calc
    _ ≤ ∑ _w ∈ m.divisors, L A * (tau m * (2 * primePeak A (shortMarkSet A) m)) := by
      refine (norm_sum_le _ _).trans (sum_le_sum fun w hw => ?_)
      rw [norm_mul]
      exact mul_le_mul (markFactor_le hm w) (mark_inner_le hw) (norm_nonneg _)
        (zero_le_one.trans (one_L _))
    _ = _ := by rw [sum_const,nsmul_eq_mul,tau]; ring

theorem mark_cauchy {A : ℕ} (hA : 1 ≤ A) (k : ℕ) (f : ℕ → ℝ) :
    (∑ m ∈ Icc 1 A, tau m ^ k * f m)^2 ≤
      L A ^ (2 ^ (k*2)) * ∑ m ∈ Icc 1 A, (m:ℝ) * f m ^ 2 := by
  let a := fun m : ℕ => tau m ^ k / Real.sqrt m
  let b := fun m : ℕ => Real.sqrt m * f m
  have ha : ∑ m ∈ Icc 1 A, a m ^ 2 ≤ L A ^ (2 ^ (k*2)) := by
    refine le_trans (le_of_eq ?_) (tau_harm hA (k*2))
    refine sum_congr rfl fun m _ => ?_
    dsimp only [a]
    rw [div_pow, Real.sq_sqrt (Nat.cast_nonneg _), pow_mul]
  have hb : ∑ m ∈ Icc 1 A, b m ^ 2 = ∑ m ∈ Icc 1 A, (m:ℝ) * f m ^ 2 := by
    refine sum_congr rfl fun m _ => ?_
    dsimp only [b]
    rw [mul_pow,Real.sq_sqrt (Nat.cast_nonneg _)]
  have he : ∑ m ∈ Icc 1 A, tau m ^ k * f m = ∑ m ∈ Icc 1 A, a m * b m := by
    refine sum_congr rfl fun m hm => ?_
    have hp : 0 < m := (mem_Icc.mp hm).1
    dsimp only [a,b]
    rw [← mul_assoc,div_mul_cancel₀ _ (by positivity)]
  rw [he,← hb]
  exact (sum_mul_sq_le_sq_mul_sq _ a b).trans
    (mul_le_mul_of_nonneg_right ha (sum_nonneg fun _ _ => sq_nonneg _))

theorem marked_peak_bound {A : ℕ} (hA : 1 ≤ A) :
    ‖centeredSum cofactorRow A‖ ^ 2 ≤ 4 * L A ^ 18 * peakMass A (shortMarkSet A) := by
  have ht : ‖centeredSum cofactorRow A‖ ≤
      2 * L A * ∑ m ∈ Icc 1 A, tau m ^ 2 * primePeak A (shortMarkSet A) m := by
    rw [marked_windows,mul_sum]
    exact (norm_sum_le _ _).trans (sum_le_sum fun m hm => mark_pointwise (mem_Icc.mp hm).2)
  have hc : (∑ m ∈ Icc 1 A, tau m ^ 2 * primePeak A (shortMarkSet A) m)^2 ≤
    L A ^ 16 * peakMass A (shortMarkSet A) := mark_cauchy hA 2 (primePeak A (shortMarkSet A))
  refine (pow_le_pow_left₀ (norm_nonneg _) ht 2).trans ?_
  rw [mul_pow]
  exact (mul_le_mul_of_nonneg_left hc (sq_nonneg _)).trans_eq (by ring)

theorem long_mass_bound {A : ℕ} (hA : 1 ≤ A) :
    ‖centeredSum primeRow A‖ ^ 2 ≤ L A ^ 3 * longMass A := by
  let f := fun m => ‖markPrefix A (longMarkSet A) m A‖
  have hl : (longMarkSet A).filter (fun p => p ≤ A) = longMarkSet A :=
    filter_true_of_mem fun p hp => (mem_Icc.mp (mem_filter.mp hp).1).2
  have ht : ‖centeredSum primeRow A‖ ≤ L A * ∑ m ∈ Icc 1 A, f m := by
    rw [prime_columns,mul_sum]
    refine (norm_sum_le _ _).trans (sum_le_sum fun m hm => ?_)
    dsimp only [f,markPrefix]
    rw [hl,norm_mul]
    exact mul_le_mul_of_nonneg_right (logLong_le (mem_Icc.mp hm).2) (norm_nonneg _)
  have hc : (∑ m ∈ Icc 1 A, f m)^2 ≤ L A * longMass A := by
    simpa only [pow_zero,one_mul,Nat.zero_mul, pow_one, f, longMass] using mark_cauchy hA 0 f
  refine (pow_le_pow_left₀ (norm_nonneg _) ht 2).trans ?_
  rw [mul_pow]
  exact (mul_le_mul_of_nonneg_left hc (sq_nonneg _)).trans_eq (by ring)

def peakTest : Prop :=
  ∀ᶠ A : ℕ in atTop, Even A →
    4 * L A ^ 20 * peakMass A (shortMarkSet A) ≤ (A:ℝ)^2

def longTest : Prop :=
  ∀ᶠ A : ℕ in atTop, Even A → L A ^ 5 * longMass A ≤ (A:ℝ)^2

theorem small_even_sqr {f : ℕ → ℂ}
    (h : ∀ᶠ A in atTop, Even A → ‖f A‖^2 * L A^2 ≤ (A:ℝ)^2) :
    smallOnEven f := by
  intro ε hε
  obtain ⟨N,hN⟩ := eventually_atTop.1 (h.and (L_atTop.eventually (eventually_ge_atTop (1/ε))))
  refine ⟨N,fun A hA he => ?_⟩
  obtain ⟨hb,hL⟩ := hN A hA
  specialize hb he
  rw [← mul_pow] at hb
  have hl : ‖f A‖ * L A ≤ A := le_of_sq_le_sq hb (Nat.cast_nonneg _)
  refine (Complex.abs_re_le_norm _).trans ?_
  apply le_of_mul_le_mul_right _ (zero_lt_one.trans_le (one_L A))
  rw [mul_right_comm ε]
  exact hl.trans (le_mul_of_one_le_left (Nat.cast_nonneg _) ((div_le_iff₀' hε).mp hL))

theorem cofactor_of_peak (h : peakTest) : smallOnEven (centeredSum cofactorRow) := by
  apply small_even_sqr
  filter_upwards [eventually_ge_atTop 1,h] with A hA ht he
  refine (mul_le_mul_of_nonneg_right (marked_peak_bound hA) (sq_nonneg (L A))).trans ?_
  exact le_trans (le_of_eq (by ring)) (ht he)

theorem prime_of_long (h : longTest) : smallOnEven (centeredSum primeRow) := by
  apply small_even_sqr
  filter_upwards [eventually_ge_atTop 1,h] with A hA ht he
  refine (mul_le_mul_of_nonneg_right (long_mass_bound hA) (sq_nonneg (L A))).trans ?_
  exact le_trans (le_of_eq (by ring)) (ht he)

theorem two_bd_iff_prime_of_peak (h : peakTest) :
    receiptStatement ↔ smallOnEven (centeredSum primeRow) :=
  two_bd_iff_centered_prime_of_cofactor (cofactor_of_peak h)

theorem two_bd_of_peak_long (hc : peakTest) (hp : longTest) : receiptStatement :=
  (two_bd_iff_prime_of_peak hc).mpr (prime_of_long hp)

end GoldbachCollab.MajorBridge
end
