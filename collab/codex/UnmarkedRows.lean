import PrimeRowTransfer
import LogRows
import Mathlib.NumberTheory.ArithmeticFunction.Misc

/-! Note 289. A nonzero unmarked prefix forces many distinct prime factors. -/
noncomputable section
open GoldbachB13Mid GoldbachCollab.Moments.A19 Finset Filter
open scoped Classical
namespace GoldbachCollab.MajorBridge

def Marked (A a : ℕ) : Prop :=
  ∃ p ∈ a.primeFactors, Real.sqrt (Real.log (2 * (A : ℝ))) < Real.log p ∧ p ≤ Y A

def markedRow (A n a : ℕ) : ℂ := if Marked A a then original A n a else 0

def unmarkedRow (A n a : ℕ) : ℂ :=
  if a.minFac ≤ Y A ∧ ¬ Marked A a then original A n a else 0

theorem large_squarefree_witness {A a : ℕ} (hA : 1 ≤ A) (ha : 1 < a)
    (hy : a.minFac ≤ Y A) (hμ : muPrefix A a ≠ 0) :
    ∃ d : ℕ, U A < d ∧ d ∣ a ∧ d ∣ (Y A).factorial ∧ Squarefree d := by
  let w := Nat.gcd a (Y A).factorial
  have hw : 0 < w := Nat.gcd_pos_of_pos_left _ (by omega)
  have hw1 : w ≠ 1 := by
    have hp := Nat.minFac_prime (show a ≠ 1 by omega)
    have hd : a.minFac ∣ w := Nat.dvd_gcd (Nat.minFac_dvd a) (hp.dvd_factorial.mpr hy)
    exact fun h => hp.ne_one (Nat.eq_one_of_dvd_one (h ▸ hd))
  have huy : U A ≤ Y A :=
    Nat.floor_mono (Real.rpow_le_rpow_of_exponent_le (by exact_mod_cast hA : (1 : ℝ) ≤ A)
      (show (1/16 : ℝ) ≤ 127/1000 by norm_num))
  have hs : (Icc 1 (U A)).filter (fun d => d ∣ a) ⊆ w.divisors := by
    intro d hd
    obtain ⟨hi, hda⟩ := mem_filter.mp hd
    obtain ⟨h1, h2⟩ := mem_Icc.mp hi
    exact Nat.mem_divisors.mpr ⟨Nat.dvd_gcd hda (Nat.dvd_factorial h1 (h2.trans huy)), hw.ne'⟩
  by_contra hno
  apply hμ
  unfold muPrefix
  rw [sum_subset hs (by
    intro d hd hmiss
    have hdw := (Nat.mem_divisors.mp hd).1
    have hda := hdw.trans (Nat.gcd_dvd_left a (Y A).factorial)
    have hdu : U A < d := lt_of_not_ge fun hle =>
      hmiss (mem_filter.mpr ⟨mem_Icc.mpr ⟨Nat.pos_of_dvd_of_pos hdw hw, hle⟩, hda⟩)
    have hn : ¬Squarefree d := fun hsq =>
      hno ⟨d, hdu, hda, hdw.trans (Nat.gcd_dvd_right _ _), hsq⟩
    rw [ArithmeticFunction.moebius_eq_zero_of_not_squarefree hn, Int.cast_zero])]
  have hsum : ∑ d ∈ w.divisors, ArithmeticFunction.moebius d = 0 := by
    rw [← ArithmeticFunction.coe_mul_zeta_apply, ArithmeticFunction.moebius_mul_coe_zeta,
      ArithmeticFunction.one_apply, ite_eq_right hw1]
  rw [← Int.cast_sum, hsum, Int.cast_zero]

theorem tau_primeFactors_lower {d : ℕ} (hd : d ≠ 0) :
    (2 : ℝ) ^ d.primeFactors.card ≤ tau d := by
  suffices (2 : ℕ) ^ d.primeFactors.card ≤ d.divisors.card by
    unfold tau
    exact_mod_cast this
  rw [Nat.card_divisors hd, ← prod_const]
  apply Finset.prod_le_prod
  intro p hp
  obtain ⟨hpp, hpd, _⟩ := Nat.mem_primeFactors.mp hp
  have := hpp.factorization_pos_of_dvd hd hpd
  omega

theorem witness_log_bound {A d : ℕ} (hA : 2 ≤ A) (hd : U A < d) (hsq : Squarefree d)
    (hp : ∀ p ∈ d.primeFactors, Real.log p ≤ Real.sqrt (Real.log (2 * (A : ℝ)))) :
    L A ≤ 4096 * (d.primeFactors.card : ℝ)^2 := by
  let R := Real.log (2 * (A : ℝ))
  have ha : (2 : ℝ) ≤ A := by exact_mod_cast hA
  have ha0 : (0 : ℝ) < A := by linarith
  have hR : 1/2 < R := by
    have := Real.log_le_log (by norm_num : (0 : ℝ) < 2) (show (2 : ℝ) ≤ 2*A by linarith)
    unfold R
    linarith [Real.log_two_gt_d9]
  have hL : L A ≤ 4 * R := by
    have h := Real.log_le_log (by positivity : 0 < (A : ℝ) + 2)
      (show (A : ℝ) + 2 ≤ 2*A by linarith)
    unfold L
    change Real.log ((A : ℝ) + 2) ≤ R at h
    linarith
  have hlow : R ≤ 32 * Real.log d := by
    have hlt : (A : ℝ) ^ (1/16 : ℝ) < d := Nat.lt_of_floor_lt hd
    have hh := Real.log_lt_log (by positivity) hlt
    rw [Real.log_rpow ha0] at hh
    unfold R
    rw [Real.log_mul (by norm_num) ha0.ne']
    linarith [Real.log_le_log (by norm_num) ha]
  have hupp : Real.log d ≤ d.primeFactors.card * Real.sqrt R := by
    have he : ∏ p ∈ d.primeFactors, (p : ℝ) = d := by
      rw [← Nat.cast_prod, Nat.prod_primeFactors_of_squarefree hsq]
    calc
      _ = ∑ p ∈ d.primeFactors, Real.log p := by
        rw [← Real.log_prod (f := fun p : ℕ => (p : ℝ)) (by
          intro p h
          exact_mod_cast (Nat.mem_primeFactors.mp h).1.ne_zero), he]
      _ ≤ ∑ _p ∈ d.primeFactors, Real.sqrt R := sum_le_sum hp
      _ = _ := by rw [sum_const, nsmul_eq_mul]
  have hpos := Real.sqrt_pos.mpr (show 0 < R by linarith)
  have hs := Real.sq_sqrt (show 0 ≤ R by linarith)
  have hb : Real.sqrt R ≤ 32 * d.primeFactors.card := by
    apply le_of_mul_le_mul_right _ hpos
    linarith
  have ht := pow_le_pow_left₀ hpos.le hb 2
  linarith

theorem unmarked_tau_log {A n a : ℕ} (hA : 2 ≤ A) (hn : 0 < n) (ha : a ∈ left A n)
    (hne : unmarkedRow A n a ≠ 0) :
    1 ≤ tau n ∧ L A ≤ 16384 * (Real.log (tau n))^2 := by
  obtain ⟨hd, hu, _⟩ := mem_filter.mp ha
  have han := (Nat.mem_divisors.mp hd).1
  have ha1 := lt_of_le_of_lt (cutoffs (show 1 ≤ A by omega)).1 hu
  unfold unmarkedRow at hne
  split at hne
  next h =>
    have hμ : muPrefix A a ≠ 0 := fun he => hne (by simp [original, he])
    obtain ⟨d, hl, hda, hdf, hsq⟩ := large_squarefree_witness (by omega) ha1 h.1 hμ
    have hb := witness_log_bound hA hl hsq (by
      intro p hp
      obtain ⟨hpp, hpd, _⟩ := Nat.mem_primeFactors.mp hp
      exact le_of_not_gt fun he => h.2 ⟨p, Nat.mem_primeFactors.mpr
        ⟨hpp, hpd.trans hda, by omega⟩, he, hpp.dvd_factorial.mp (hpd.trans hdf)⟩)
    have ht := (tau_primeFactors_lower (show d ≠ 0 by omega)).trans (tau_dvd (hda.trans han) hn)
    refine ⟨(one_le_pow₀ (by norm_num : (1 : ℝ) ≤ 2)).trans ht, ?_⟩
    have ht' := Real.log_le_log (by positivity) ht
    rw [Real.log_pow] at ht'
    have hcard : (d.primeFactors.card : ℝ) ≤ 2 * Real.log (tau n) := by
      have hh := mul_le_mul_of_nonneg_left
        (show (1:ℝ)/2 ≤ Real.log 2 by linarith [Real.log_two_gt_d9])
        (Nat.cast_nonneg (α := ℝ) d.primeFactors.card)
      linarith
    have := pow_le_pow_left₀ (Nat.cast_nonneg _) hcard 2
    linarith
  next => contradiction

theorem eventually_unmarked_tau (j : ℕ) :
    ∀ᶠ A in atTop, ∀ n : ℕ, 0 < n → ∀ a ∈ left A n, unmarkedRow A n a ≠ 0 →
      L A ^ j ≤ tau n := by
  let k := 2 * (j + 1)
  filter_upwards [eventually_ge_atTop 2,
    L_atTop.eventually (eventually_ge_atTop ((16384:ℝ)^(j+1) * k.factorial)),
    L_atTop.eventually (eventually_ge_atTop 1)] with A hA hbig hL
  intro n hn a ha he
  obtain ⟨h1, h2⟩ := unmarked_tau_log hA hn ha he
  have hL0 : 0 < L A := by linarith
  apply le_of_mul_le_mul_right _ hL0
  calc
    _ = L A ^ (j+1) := (pow_succ _ _).symm
    _ ≤ (16384 * (Real.log (tau n))^2)^(j+1) := pow_le_pow_left₀ hL0.le h2 _
    _ = 16384^(j+1) * (Real.log (tau n))^k := by rw [mul_pow, ← pow_mul]
    _ ≤ 16384^(j+1) * ((k.factorial:ℝ) * tau n) :=
      mul_le_mul_of_nonneg_left (log_pow_factor h1 k) (by positivity)
    _ ≤ tau n * L A := by
      rw [← mul_assoc, mul_comm (tau n)]
      exact mul_le_mul_of_nonneg_right hbig (tau_nonneg n)

theorem paired_divisor_bound {A n x y : ℕ} (hn : 0 < n) (hnA : n ≤ A)
    (hx : x ∣ n) (hy : y ∣ n) :
    ‖muPrefix A x * (ArithmeticFunction.vonMangoldt y : ℂ)‖ ≤ tau n * L A := by
  rw [← prefix_cast, norm_mul, Complex.norm_real, Complex.norm_real, Real.norm_eq_abs,
    Real.norm_eq_abs, abs_of_nonneg ArithmeticFunction.vonMangoldt_nonneg]
  refine mul_le_mul ((P_le (Nat.pos_of_dvd_of_pos hx hn) A).trans (tau_dvd hx hn))
    (ArithmeticFunction.vonMangoldt_le_log.trans ?_) ArithmeticFunction.vonMangoldt_nonneg
    (tau_nonneg n)
  have h₁ := Nat.pos_of_dvd_of_pos hy hn
  have h₂ := (Nat.le_of_dvd hn hy).trans hnA
  have h₃ : (y : ℝ) ≤ (A : ℝ) + 2 := (Nat.cast_le.mpr h₂).trans (by linarith)
  exact (Real.log_le_log (by positivity) h₃).trans (le_add_of_nonneg_left zero_le_one)

theorem divisor_sum_bound {n A : ℕ} {s : Finset ℕ} {f : ℕ → ℂ}
    (hs : s ⊆ n.divisors) (h : ∀ x ∈ s, ‖f x‖ ≤ tau n * L A) :
    ‖∑ x ∈ s, f x‖ ≤ tau n ^ 2 * L A := by
  refine (norm_sum_le _ _).trans ((sum_le_sum h).trans ?_)
  rw [sum_const, nsmul_eq_mul, sq, mul_assoc]
  exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (card_le_card hs))
    (mul_nonneg (tau_nonneg n) (zero_le_one.trans (one_L A)))

theorem unmarked_left_bound {A n : ℕ} (hn : 0 < n) (hnA : n ≤ A) :
    ‖∑ a ∈ left A n, unmarkedRow A n a‖ ≤ tau n ^ 2 * L A := by
  apply divisor_sum_bound (filter_subset _ _)
  intro a ha
  have hd := (Nat.mem_divisors.mp (mem_filter.mp ha).1).1
  unfold unmarkedRow
  split
  · exact paired_divisor_bound hn hnA hd (Nat.div_dvd_of_dvd hd)
  · rw [norm_zero]
    exact mul_nonneg (tau_nonneg n) (zero_le_one.trans (one_L A))

theorem original_right_bound {A n : ℕ} (hn : n < A) :
    ‖right A n‖ ≤ tau (A-n) ^ 2 * L A := by
  have hm := Nat.sub_pos_of_lt hn
  unfold right
  rw [← sum_filter]
  apply divisor_sum_bound
  · intro b hb
    exact Nat.mem_divisors.mpr ⟨(mem_filter.mp hb).2, hm.ne'⟩
  · intro b hb
    have hd := (mem_filter.mp hb).2
    rw [mul_comm]
    exact paired_divisor_bound hm (Nat.sub_le ..) (Nat.div_dvd_of_dvd hd) hd

theorem tau_product_fifth {x y : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) :
    x^3 * y^2 ≤ x^5 + y^5 := by
  rcases le_total y x with h|h
  · calc
      _ ≤ x^3 * x^2 := by gcongr
      _ = x^5 := by ring
      _ ≤ _ := le_add_of_nonneg_right (by positivity)
  · calc
      _ ≤ y^3 * y^2 := by gcongr
      _ = y^5 := by ring
      _ ≤ _ := le_add_of_nonneg_left (by positivity)

theorem unmarked_term_bound (J A n : ℕ) (hn : 0 < n) (hnA : n < A)
    (hh : ∀ a ∈ left A n, unmarkedRow A n a ≠ 0 → L A ^ (J+34) ≤ tau n) :
    ‖(∑ a ∈ left A n, unmarkedRow A n a) * right A n‖ * L A ^ (J+32) ≤
      tau n ^ 5 + tau (A-n) ^ 5 := by
  have hL := zero_le_one.trans (one_L A)
  have hx := tau_nonneg n
  have hy := tau_nonneg (A-n)
  by_cases hz : ∀ a ∈ left A n, unmarkedRow A n a = 0
  · rw [sum_eq_zero hz, zero_mul, norm_zero, zero_mul]
    positivity
  push Not at hz
  obtain ⟨a, ha, he⟩ := hz
  rw [norm_mul]
  calc
    _ ≤ (tau n ^ 2 * L A) * (tau (A-n) ^ 2 * L A) * L A ^ (J+32) :=
      mul_le_mul_of_nonneg_right (mul_le_mul (unmarked_left_bound hn hnA.le)
        (original_right_bound hnA) (norm_nonneg _) (by positivity)) (by positivity)
    _ = L A ^ (J+34) * (tau n ^ 2 * tau (A-n) ^ 2) := by ring
    _ ≤ tau n * (tau n ^ 2 * tau (A-n) ^ 2) :=
      mul_le_mul_of_nonneg_right (hh a ha he) (by positivity)
    _ = tau n^3 * tau (A-n)^2 := by ring
    _ ≤ _ := tau_product_fifth hx hy

theorem reflected_fifth {A : ℕ} (hA : 1 ≤ A) :
    ∑ n ∈ Ioo (edge A) (A-edge A), (tau n ^ 5 + tau (A-n) ^ 5) ≤
      2 * (A : ℝ) * L A ^ 32 := by
  have hb : ∀ n ∈ Ioo (edge A) (A-edge A), 0 < n ∧ n < A := by
    intro n hn
    obtain ⟨h, h'⟩ := mem_Ioo.mp hn
    omega
  rw [sum_add_distrib, mul_assoc, two_mul]
  apply add_le_add
  · refine le_trans (sum_le_sum_of_subset_of_nonneg ?_ ?_) (tau_fifth hA)
    · intro n hn
      exact mem_Icc.mpr ⟨(hb n hn).1, (hb n hn).2.le⟩
    · exact fun i _ _ => pow_nonneg (tau_nonneg i) _
  · refine le_trans (sum_le_sum_of_injOn (fun i => A-i) ?_ ?_ (fun _ _ => le_rfl)
      (fun i _ _ => pow_nonneg (tau_nonneg i) _)) (tau_fifth hA)
    · intro i hi j hj he
      have := (hb i hi).2
      have := (hb j hj).2
      dsimp at he
      omega
    · intro i hi
      obtain ⟨n, hn, rfl⟩ := mem_image.mp hi
      exact mem_Icc.mpr ⟨Nat.sub_pos_of_lt (hb n hn).2, Nat.sub_le ..⟩

theorem unmarked_all_log (J : ℕ) :
    ∀ᶠ A in atTop, ‖aggregate unmarkedRow A‖ * L A ^ J ≤ 2 * (A : ℝ) := by
  filter_upwards [eventually_ge_atTop 1, eventually_unmarked_tau (J+34)] with A hA h
  have hL := zero_lt_one.trans_le (one_L A)
  apply le_of_mul_le_mul_right _ (pow_pos hL 32)
  rw [mul_assoc, ← pow_add, aggregate]
  refine le_trans (mul_le_mul_of_nonneg_right (norm_sum_le _ _) (by positivity)) ?_
  rw [sum_mul]
  refine le_trans (sum_le_sum ?_) (reflected_fifth hA)
  intro n hn
  obtain ⟨hlo, hhi⟩ := mem_Ioo.mp hn
  exact unmarked_term_bound J A n (by omega) (by omega) (h n (by omega))

theorem unmarked_small : smallOnEven (aggregate unmarkedRow) := by
  intro ε hε
  obtain ⟨N, hN⟩ := eventually_atTop.1 ((unmarked_all_log 1).and
    (L_atTop.eventually (eventually_ge_atTop (2/ε))))
  refine ⟨N, fun A hA _ => ?_⟩
  obtain ⟨hb, hL⟩ := hN A hA
  rw [pow_one] at hb
  refine (Complex.abs_re_le_norm _).trans ?_
  apply le_of_mul_le_mul_right _ (zero_lt_one.trans_le (one_L A))
  rw [mul_right_comm ε]
  exact hb.trans (mul_le_mul_of_nonneg_right ((div_le_iff₀' hε).mp hL) (Nat.cast_nonneg _))

theorem marked_row_split {A : ℕ} (hA : 1 ≤ A) (n a : ℕ) :
    small A n a + middle A n a = markedRow A n a + unmarkedRow A n a := by
  have hz := (cutoffs hA).2.1
  have he : Marked A a → a.minFac ≤ Y A := by
    rintro ⟨p, hp, _, ht⟩
    obtain ⟨hpp, hpd, _⟩ := Nat.mem_primeFactors.mp hp
    exact (Nat.minFac_le_of_dvd hpp.two_le hpd).trans ht
  have hR : markedRow A n a + unmarkedRow A n a =
      if a.minFac ≤ Y A then original A n a else 0 := by
    by_cases hm : Marked A a
    · simp [markedRow, unmarkedRow, hm, he hm]
    · simp [markedRow, unmarkedRow, hm]
  rw [hR]
  rcases le_or_gt a.minFac (Z A) with h|h
  · simp [small, middle, h, not_lt.mpr h, h.trans hz]
  · simp [small, middle, h, not_le.mpr h]

theorem marked_split {A : ℕ} (hA : 1 ≤ A) :
    aggregate small A + aggregate middle A = aggregate markedRow A + aggregate unmarkedRow A := by
  unfold aggregate
  simp only [← sum_add_distrib, ← add_mul]
  exact sum_congr rfl fun n _ => congrArg (· * right A n)
    (sum_congr rfl fun a _ => marked_row_split hA n a)

theorem prime_difference_iff_marked :
    smallOnEven (fun A => aggregate original A - aggregate primeRow A) ↔
    smallOnEven (aggregate markedRow) := by
  refine prime_difference_iff_combined.trans (small_iff_of_difference ?_)
  intro ε hε
  obtain ⟨N, hN⟩ := unmarked_small ε hε
  refine ⟨max 1 N, fun A hA he => ?_⟩
  simpa only [marked_split (le_of_max_le_left hA), add_sub_cancel_left]
    using hN A (le_of_max_le_right hA) he

theorem two_bd_iff_primeRow_of_marked (hm : smallOnEven (aggregate markedRow)) :
    receiptStatement ↔ smallOnEven (aggregate primeRow) :=
  two_bd_iff_primeRow_of_difference (prime_difference_iff_marked.mpr hm)

theorem exceptional_all_log (J : ℕ) :
    ∀ᶠ A in atTop, ‖aggregate exceptional A‖ * L A ^ J ≤ (A : ℝ) := by
  have hpow := power_log_any (p:=15/16) (t:=0) (a:=0) (b:=5+J) (by norm_num)
    (D:=1) le_rfl (K:=16) (by norm_num) (e:=1) (by norm_num)
  filter_upwards [eventually_ge_atTop 1, hpow] with A hA hp
  have ha : (1:ℝ) ≤ A := by exact_mod_cast hA
  have hL := zero_lt_one.trans_le (one_L A)
  have hl : Real.log A ≤ L A :=
    (Real.log_le_log (zero_lt_one.trans_le ha) (show (A:ℝ) ≤ (A:ℝ)+2 by linarith)).trans
      (le_add_of_nonneg_left zero_le_one)
  have hlog := Real.log_nonneg ha
  have hsmall : (Nat.log 2 A : ℝ) ≤ 2 * L A := by
    apply (natlog_real hA).trans
    rw [div_le_iff₀ (Real.log_pos (by norm_num : (1:ℝ) < 2))]
    nlinarith [Real.log_two_gt_d9]
  simp only [pow_zero, one_mul, mul_one] at hp
  calc
    _ ≤ (2 * (A:ℝ)^(15/16:ℝ) * (Nat.log 2 A:ℝ)^3 * (Real.log A)^2) * L A ^ J :=
      mul_le_mul_of_nonneg_right (exceptional_finite hA) (by positivity)
    _ ≤ (2 * (A:ℝ)^(15/16:ℝ) * (2 * L A)^3 * (L A)^2) * L A ^ J := by gcongr
    _ = 16 * (A:ℝ)^(15/16:ℝ) * L A ^ (5+J) := by ring
    _ ≤ _ := hp

theorem integral_prime_marked_all_log (J : ℕ) :
    ∀ᶠ A in atTop,
      ‖originalIntegral A - (aggregate primeRow A + aggregate markedRow A)‖ * L A ^ J ≤
        4 * (A : ℝ) := by
  filter_upwards [eventually_ge_atTop 1, pointwise_comparison_log J,
    unmarked_all_log J, exceptional_all_log J] with A hA hi hu he
  have hL := zero_lt_one.trans_le (one_L A)
  have hi' := (le_div_iff₀ (pow_pos hL J)).mp hi
  have hid : originalIntegral A - (aggregate primeRow A + aggregate markedRow A) =
      originalIntegral A - aggregate original A + aggregate unmarkedRow A +
      aggregate exceptional A := by rw [exact_split hA, marked_split hA]; ring
  rw [hid]
  refine le_trans (mul_le_mul_of_nonneg_right
    ((norm_add_le _ _).trans (add_le_add (norm_add_le _ _) le_rfl)) (pow_pos hL J).le) ?_
  rw [add_mul, add_mul]
  linarith

#print axioms unmarked_all_log
#print axioms prime_difference_iff_marked
#print axioms two_bd_iff_primeRow_of_marked
#print axioms integral_prime_marked_all_log

/-- The exact weight in 013 (4), also when the mark occurs more than once. -/
theorem prefix_at_prime {p : ℕ} (hp : p.Prime) (A w : ℕ) :
    muPrefix A (p*w) =
      ∑ i ∈ Icc 1 (U A) with i ∣ w ∧ ¬p ∣ i ∧ U A < p*i,
        (ArithmeticFunction.moebius i : ℂ) := by
  let f := fun i : ℕ => (ArithmeticFunction.moebius i : ℂ)
  let S := (Icc 1 (U A)).filter (fun d => d ∣ p*w)
  let T := (Icc 1 (U A)).filter (fun i => i ∣ w ∧ ¬p ∣ i)
  have hu : S.filter (fun i => ¬p ∣ i) = T := by
    ext i
    simp only [S, T, mem_filter]
    constructor
    · rintro ⟨⟨h1, h2⟩, h3⟩
      exact ⟨h1, (hp.coprime_iff_not_dvd.mpr h3).symm.dvd_of_dvd_mul_left h2, h3⟩
    · rintro ⟨h1, h2, h3⟩
      exact ⟨⟨h1, dvd_mul_of_dvd_right h2 _⟩, h3⟩
  have hv : T.filter (fun i => ¬p*i ≤ U A) =
      (Icc 1 (U A)).filter (fun i => i ∣ w ∧ ¬p ∣ i ∧ U A < p*i) := by
    ext i
    simp only [T, mem_filter, not_le, and_assoc]
  have hzero : ∑ d ∈ S with p*p ∣ d, f d = 0 := by
    apply sum_eq_zero
    intro d hd
    have hs : ¬Squarefree d := fun h =>
      Nat.squarefree_iff_prime_squarefree.mp h p hp (mem_filter.mp hd).2
    simp [f, ArithmeticFunction.moebius_eq_zero_of_not_squarefree hs]
  have hpair : ∑ d ∈ S with p ∣ d, f d =
      -(∑ i ∈ T with p*i ≤ U A, f i) := by
    rw [← sum_filter_add_sum_filter_not (S.filter (fun d => p ∣ d)) (fun d => p*p ∣ d)]
    have hd : (S.filter (fun d => p ∣ d)).filter (fun d => p*p ∣ d) =
        S.filter (fun d => p*p ∣ d) := by
      ext d
      simp only [mem_filter]
      exact ⟨fun h => ⟨h.1.1, h.2⟩, fun h =>
        ⟨⟨h.1, dvd_trans (dvd_mul_right p p) h.2⟩, h.2⟩⟩
    rw [hd, hzero, zero_add, ← sum_neg_distrib]
    symm
    apply sum_bij (fun i _ => p*i)
    · intro i hi
      simp only [T, mem_filter, mem_Icc] at hi
      obtain ⟨⟨⟨hi1, _⟩, hiw, hpi⟩, hiu⟩ := hi
      simp only [S, mem_filter, mem_Icc, Nat.mul_dvd_mul_iff_left hp.pos]
      exact ⟨⟨⟨⟨Nat.mul_pos hp.pos hi1, hiu⟩, hiw⟩, dvd_mul_right p i⟩, hpi⟩
    · exact fun _ _ _ _ he => Nat.eq_of_mul_eq_mul_left hp.pos he
    · intro d hd'
      simp only [S, mem_filter, mem_Icc] at hd'
      obtain ⟨⟨⟨⟨h1, h2⟩, h3⟩, ⟨i, rfl⟩⟩, h4⟩ := hd'
      rw [Nat.mul_dvd_mul_iff_left hp.pos] at h3 h4
      refine ⟨i, ?_, rfl⟩
      have hip := Nat.pos_of_dvd_of_pos (dvd_mul_left i p) h1
      have hiu := (Nat.le_of_dvd h1 (dvd_mul_left i p)).trans h2
      exact mem_filter.mpr ⟨mem_filter.mpr ⟨mem_Icc.mpr ⟨hip, hiu⟩, h3, h4⟩, h2⟩
    · intro i hi
      have hc := hp.coprime_iff_not_dvd.mpr (mem_filter.mp (mem_filter.mp hi).1).2.2
      simp [f, ArithmeticFunction.isMultiplicative_moebius.map_mul_of_coprime hc,
        ArithmeticFunction.moebius_apply_prime hp]
  change ∑ d ∈ S, f d = _
  rw [← sum_filter_add_sum_filter_not S (fun d => p ∣ d), hu, hpair,
    ← sum_filter_add_sum_filter_not T (fun i => p*i ≤ U A), hv, neg_add_cancel_left]

theorem prefix_at_simple_prime {p w : ℕ} (hp : p.Prime) (hw : ¬p ∣ w) (A : ℕ) :
    muPrefix A (p*w) =
      ∑ i ∈ Icc 1 (U A) with i ∣ w ∧ U A < p*i, (ArithmeticFunction.moebius i : ℂ) := by
  rw [prefix_at_prime hp]
  apply sum_congr _ (fun _ _ => rfl)
  ext i
  simp only [mem_filter]
  exact ⟨fun h => ⟨h.1, h.2.1, h.2.2.2⟩,
    fun h => ⟨h.1, h.2.1, fun hi => hw (hi.trans h.2.1), h.2.2⟩⟩

#print axioms prefix_at_prime
#print axioms prefix_at_simple_prime

theorem two_bd_iff_prime_plus_marked :
    receiptStatement ↔ smallOnEven (fun A => aggregate primeRow A + aggregate markedRow A) := by
  refine two_bd_iff_a19f.trans (target_def.trans (small_iff_of_difference ?_))
  intro ε hε
  obtain ⟨N, hN⟩ := small_add unmarked_small exceptional_small ε hε
  refine ⟨max 1 N, fun A hA he => ?_⟩
  have h1 := le_of_max_le_left hA
  have hid : aggregate original A - (aggregate primeRow A + aggregate markedRow A) =
      aggregate unmarkedRow A + aggregate exceptional A := by
    rw [exact_split h1, marked_split h1]
    ring
  simpa only [hid] using hN A (le_of_max_le_right hA) he

#print axioms two_bd_iff_prime_plus_marked

end GoldbachCollab.MajorBridge
end
