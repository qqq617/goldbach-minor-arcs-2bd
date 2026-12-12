import MarkedCofactor

/-! Note 291. A uniform cutoff for the common factor in the right column. -/
noncomputable section
open GoldbachB13Mid GoldbachCollab.Moments.A19 Finset Filter
open scoped Classical
namespace GoldbachCollab.MajorBridge

def largeShared (A k : ℕ) : Finset ℕ :=
  (A.primeFactors.filter (fun p : ℕ => L A ^ k ≤ (p:ℝ))).biUnion fun p => multiplesTo A p

def shortGcd (A e : ℕ) : Prop :=
  Real.log (e.gcd A) ≤ (Real.log (L A))^3

def shortPrefix (A c : ℕ) : ℂ :=
  ∑ e ∈ Icc 1 (U A) with e ∣ c ∧ Squarefree e ∧ shortGcd A e,
    (ArithmeticFunction.moebius e : ℂ)

def shortRight (A n : ℕ) : ℂ :=
  ∑ b ∈ primes A with b ∣ A-n, (Real.log b:ℂ) * shortPrefix A ((A-n)/b)

def cofactorCut (A : ℕ) : ℂ :=
  ∑ n ∈ Ioo (edge A) (A-edge A), (∑ a ∈ left A n, cofactorRow A n a) * shortRight A n

theorem largeShared_card {A : ℕ} (hA : 1 ≤ A) (k : ℕ) :
    ((largeShared A k).card : ℝ) * L A ^ k ≤ 2 * (A:ℝ) * L A := by
  let s := A.primeFactors.filter (fun p : ℕ => L A ^ k ≤ (p:ℝ))
  have hc : (largeShared A k).card ≤ ∑ p ∈ s, (multiplesTo A p).card := card_biUnion_le
  have hL := zero_lt_one.trans_le (one_L A)
  refine (mul_le_mul_of_nonneg_right (Nat.cast_le.mpr hc) (pow_pos hL k).le).trans ?_
  rw [Nat.cast_sum, sum_mul]
  calc
    _ ≤ ∑ _p ∈ s, (A:ℝ) := by
      apply sum_le_sum
      intro p hp
      exact (mul_le_mul_of_nonneg_left (mem_filter.mp hp).2
        (Nat.cast_nonneg _)).trans (multiplesTo_card _ _)
    _ ≤ (2 * L A) * A := by
      rw [sum_const, nsmul_eq_mul]
      have hs : s.card ≤ Nat.log 2 A :=
        (card_le_card (filter_subset _ _)).trans (card_primes hA le_rfl)
      exact mul_le_mul_of_nonneg_right ((Nat.cast_le.mpr hs).trans (mark_log_card_bound hA))
        (Nat.cast_nonneg _)
    _ = _ := by ring

theorem squarefree_shared_log {A n d j k : ℕ} (hn : 0 < n) (hnA : n ≤ A)
    (hdA : d ∣ A) (hdn : d ∣ n) (hd : Squarefree d)
    (ht : tau n ≤ L A ^ j) (hs : n ∉ largeShared A k) :
    Real.log d ≤ 2 * j * k * (Real.log (L A))^2 := by
  have hL := zero_lt_one.trans_le (one_L A)
  have hl := Real.log_nonneg (one_L A)
  have hb := ((tau_primeFactors_lower (Nat.pos_of_dvd_of_pos hdn hn).ne').trans
    (tau_dvd hdn hn)).trans ht
  have hh := Real.log_le_log (by positivity) hb
  rw [Real.log_pow, Real.log_pow] at hh
  have hc : (d.primeFactors.card:ℝ) ≤ 2 * j * Real.log (L A) := by
    have := mul_le_mul_of_nonneg_left
      (show (1:ℝ)/2 ≤ Real.log 2 by linarith [Real.log_two_gt_d9])
      (Nat.cast_nonneg (α := ℝ) d.primeFactors.card)
    linarith
  have hp : ∀ p ∈ d.primeFactors, Real.log p ≤ k * Real.log (L A) := by
    intro p hp
    obtain ⟨hpp, hpd, _⟩ := Nat.mem_primeFactors.mp hp
    have hlt : (p:ℝ) < L A ^ k := lt_of_not_ge fun h => hs (mem_biUnion.mpr
      ⟨p, mem_filter.mpr ⟨Nat.mem_primeFactors.mpr ⟨hpp, hpd.trans hdA, by omega⟩, h⟩,
        multiplesTo_mem hn hnA (hpd.trans hdn)⟩)
    rw [← Real.log_pow]
    exact Real.log_le_log (by exact_mod_cast hpp.pos) hlt.le
  have he : ∏ p ∈ d.primeFactors, (p : ℝ) = d := by
    rw [← Nat.cast_prod, Nat.prod_primeFactors_of_squarefree hd]
  calc
    _ = ∑ p ∈ d.primeFactors, Real.log p := by
      rw [← Real.log_prod (f := fun p : ℕ => (p : ℝ)) (by
        intro p h
        exact_mod_cast (Nat.mem_primeFactors.mp h).1.ne_zero), he]
    _ ≤ ∑ _p ∈ d.primeFactors, k * Real.log (L A) := sum_le_sum hp
    _ = (d.primeFactors.card:ℝ) * (k * Real.log (L A)) := by rw [sum_const, nsmul_eq_mul]
    _ ≤ 2 * j * Real.log (L A) * (k * Real.log (L A)) :=
      mul_le_mul_of_nonneg_right hc (by positivity)
    _ = _ := by ring

theorem shortGcd_of_small_tau {A n b e j k : ℕ} (hn : 0 < n) (hnA : n < A)
    (hb : b ∣ A-n) (he : e ∣ (A-n)/b) (hsq : Squarefree e)
    (ht : tau n ≤ L A ^ j) (hs : n ∉ largeShared A k)
    (hl : 2 * (j:ℝ) * k ≤ Real.log (L A)) : shortGcd A e := by
  have hd := Nat.gcd_dvd_left e A
  have hda := Nat.gcd_dvd_right e A
  have hm := hd.trans (he.trans (Nat.div_dvd_of_dvd hb))
  have hdn : e.gcd A ∣ n := by
    simpa only [Nat.sub_sub_self hnA.le] using Nat.dvd_sub hda hm
  unfold shortGcd
  refine (squarefree_shared_log hn hnA.le hda hdn (hsq.squarefree_of_dvd hd) ht hs).trans ?_
  rw [show (Real.log (L A))^3 = Real.log (L A) * (Real.log (L A))^2 by ring]
  exact mul_le_mul_of_nonneg_right hl (sq_nonneg _)

theorem shortRight_eq {A n j k : ℕ} (hn : 0 < n) (hnA : n < A)
    (ht : tau n ≤ L A ^ j) (hs : n ∉ largeShared A k)
    (hl : 2 * (j:ℝ) * k ≤ Real.log (L A)) : shortRight A n = right A n := by
  unfold shortRight right
  rw [← sum_filter]
  refine sum_congr rfl fun b hb => ?_
  obtain ⟨hpr,hb'⟩ := mem_filter.mp hb
  rw [ArithmeticFunction.vonMangoldt_apply_prime (mem_filter.mp hpr).2.1]
  congr 1
  apply sum_subset
  · intro e he
    exact mem_filter.mpr ⟨(mem_filter.mp he).1, (mem_filter.mp he).2.1⟩
  · intro e he hne
    obtain ⟨hi,hd⟩ := mem_filter.mp he
    have hns : ¬ Squarefree e := fun hsq => hne (mem_filter.mpr
      ⟨hi,hd,hsq,shortGcd_of_small_tau hn hnA hb' hd hsq ht hs hl⟩)
    rw [ArithmeticFunction.moebius_eq_zero_of_not_squarefree hns, Int.cast_zero]

theorem shortPrefix_bound (A : ℕ) {c : ℕ} (hc : 0 < c) : ‖shortPrefix A c‖ ≤ tau c := by
  have hs : (Icc 1 (U A)).filter (fun e => e ∣ c ∧ Squarefree e ∧ shortGcd A e)
      ⊆ c.divisors := fun _ h => Nat.mem_divisors.mpr ⟨(mem_filter.mp h).2.1, hc.ne'⟩
  have hb (d : ℕ) : ‖(ArithmeticFunction.moebius d : ℂ)‖ ≤ (1:ℝ) := by
    have he : ((mob d : ℝ) : ℂ) = (ArithmeticFunction.moebius d : ℂ) := by simp [mob]
    rw [← he, Complex.norm_real, Real.norm_eq_abs]
    exact mob_le d
  unfold shortPrefix
  refine (norm_sum_le _ _).trans ((sum_le_sum (fun i _ => hb i)).trans ?_)
  rw [sum_const, nsmul_eq_mul, mul_one]
  exact Nat.cast_le.mpr (card_le_card hs)

theorem shortRight_bound {A n : ℕ} (hn : n < A) :
    ‖shortRight A n‖ ≤ tau (A-n)^2 * L A := by
  have hm := Nat.sub_pos_of_lt hn
  unfold shortRight
  apply divisor_sum_bound
  · intro b hb
    exact Nat.mem_divisors.mpr ⟨(mem_filter.mp hb).2, hm.ne'⟩
  · intro b hb
    obtain ⟨hp,hd⟩ := mem_filter.mp hb
    have hp1 := (mem_filter.mp hp).2.1.pos
    have hv := Nat.div_dvd_of_dvd hd
    have h1 := (Nat.le_of_dvd hm hd).trans (Nat.sub_le ..)
    have h2 : (b:ℝ) ≤ (A:ℝ) + 2 := (Nat.cast_le.mpr h1).trans (by linarith)
    rw [mul_comm, norm_mul, Complex.norm_real, Real.norm_eq_abs,
      abs_of_nonneg (Real.log_nonneg (by exact_mod_cast hp1))]
    exact mul_le_mul
      ((shortPrefix_bound _ (Nat.pos_of_dvd_of_pos hv hm)).trans (tau_dvd hv hm))
      ((Real.log_le_log (by positivity) h2).trans (le_add_of_nonneg_left zero_le_one))
      (Real.log_nonneg (by exact_mod_cast hp1)) (tau_nonneg _)

def gcdChange (A n : ℕ) : ℂ :=
  (∑ a ∈ left A n, cofactorRow A n a) * (right A n - shortRight A n)

theorem gcdChange_scaled (J : ℕ) {A n : ℕ} (hn : 0 < n) (hnA : n < A)
    (hl : 2 * ((J+34:ℕ):ℝ) * (((J+34)*5:ℕ):ℝ) ≤ Real.log (L A)) :
    ‖gcdChange A n‖ * L A ^ (J+32) ≤
      2 * ((tau n ^ 5 + tau (A-n) ^ 5) +
        if n ∈ largeShared A ((J+34)*5) then L A ^ ((J+34)*5) else 0) := by
  have hL := zero_lt_one.trans_le (one_L A)
  have hx := tau_nonneg n
  have hy := tau_nonneg (A-n)
  have hc : ‖∑ a ∈ left A n, cofactorRow A n a‖ ≤ tau n ^ 2 * L A :=
    divisor_sum_bound (filter_subset _ _) fun _ ha =>
      cofactorRow_bound hn hnA.le (Nat.mem_divisors.mp (mem_filter.mp ha).1).1
  have hb : ‖gcdChange A n‖ * L A ^ (J+32) ≤
      2 * (L A ^ (J+34) * tau n ^ 2 * tau (A-n) ^ 2) := by
    rw [gcdChange, norm_mul]
    refine (mul_le_mul_of_nonneg_right (mul_le_mul hc ((norm_sub_le _ _).trans
      (add_le_add (original_right_bound hnA) (shortRight_bound hnA)))
      (norm_nonneg _) (by positivity)) (by positivity)).trans_eq ?_
    ring
  split
  next =>
    rw [pow_mul]
    exact hb.trans (mul_le_mul_of_nonneg_left
      (three_factor_fifth hx hy (by positivity)) (by norm_num))
  next he =>
    rcases le_total (tau n) (L A ^ (J+34)) with ht|ht
    · rw [gcdChange, shortRight_eq hn hnA ht he hl, sub_self, mul_zero, norm_zero, zero_mul]
      positivity
    · rw [add_zero]
      refine hb.trans (mul_le_mul_of_nonneg_left ?_ (by norm_num))
      calc
        _ ≤ tau n * tau n ^ 2 * tau (A-n) ^ 2 := by gcongr
        _ = tau n ^ 3 * tau (A-n) ^ 2 := by ring
        _ ≤ _ := tau_product_fifth hx hy

theorem cofactor_gcd_all_log (J : ℕ) :
    ∀ᶠ A in atTop, ‖aggregate cofactorRow A - cofactorCut A‖ * L A ^ J ≤ 8 * (A:ℝ) := by
  let j := J+34
  let k := j*5
  have hlog : Tendsto (fun A => Real.log (L A)) atTop atTop :=
    Real.tendsto_log_atTop.comp L_atTop
  filter_upwards [eventually_ge_atTop 1, hlog.eventually
    (eventually_ge_atTop (2 * (j:ℝ) * k))] with A hA hl
  have hL := zero_lt_one.trans_le (one_L A)
  have hid : aggregate cofactorRow A - cofactorCut A =
      ∑ n ∈ Ioo (edge A) (A-edge A), gcdChange A n := by
    unfold aggregate cofactorCut gcdChange
    simp only [mul_sub, sum_sub_distrib]
  apply le_of_mul_le_mul_right _ (pow_pos hL 32)
  rw [mul_assoc, ← pow_add, hid]
  refine le_trans (mul_le_mul_of_nonneg_right (norm_sum_le _ _) (by positivity)) ?_
  rw [sum_mul]
  have ht : ∀ n ∈ Ioo (edge A) (A-edge A), 0 < n ∧ n < A := by
    intro n hn
    obtain ⟨h1,h2⟩ := mem_Ioo.mp hn
    omega
  refine le_trans (sum_le_sum fun n hn =>
    gcdChange_scaled J (ht n hn).1 (ht n hn).2 hl) ?_
  rw [← mul_sum, sum_add_distrib]
  have hb : (∑ n ∈ Ioo (edge A) (A-edge A),
      if n ∈ largeShared A ((J+34)*5) then L A ^ ((J+34)*5) else 0) ≤ 2 * (A:ℝ) * L A := by
    rw [← sum_filter, sum_const, nsmul_eq_mul]
    exact le_trans (mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (card_le_card
      (fun _ h => (mem_filter.mp h).2))) (by positivity)) (largeShared_card hA ((J+34)*5))
  have hpow : 2 * (A:ℝ) * L A ≤ 2 * (A:ℝ) * L A ^ 32 :=
    mul_le_mul_of_nonneg_left (le_self_pow₀ (one_L A) (by decide)) (by positivity)
  linarith [reflected_fifth hA]

theorem integral_prime_cut_all_log (J : ℕ) :
    ∀ᶠ A in atTop,
      ‖originalIntegral A - (aggregate primeRow A + cofactorCut A)‖ * L A ^ J ≤
        24 * (A : ℝ) := by
  filter_upwards [integral_prime_cofactor_all_log J, cofactor_gcd_all_log J] with A hi hm
  have hid : originalIntegral A - (aggregate primeRow A + cofactorCut A) =
      originalIntegral A - (aggregate primeRow A + aggregate cofactorRow A) +
      (aggregate cofactorRow A - cofactorCut A) := by ring
  have hL := zero_lt_one.trans_le (one_L A)
  rw [hid]
  refine le_trans (mul_le_mul_of_nonneg_right (norm_add_le _ _) (pow_pos hL J).le) ?_
  rw [add_mul]
  linarith

theorem cofactor_gcd_small :
    smallOnEven (fun A => aggregate cofactorRow A - cofactorCut A) := by
  intro ε hε
  obtain ⟨N, hN⟩ := eventually_atTop.1 ((cofactor_gcd_all_log 1).and
    (L_atTop.eventually (eventually_ge_atTop (8/ε))))
  refine ⟨N, fun A hA _ => ?_⟩
  obtain ⟨hb, hL⟩ := hN A hA
  rw [pow_one] at hb
  refine (Complex.abs_re_le_norm _).trans ?_
  apply le_of_mul_le_mul_right _ (zero_lt_one.trans_le (one_L A))
  rw [mul_right_comm ε]
  exact hb.trans (mul_le_mul_of_nonneg_right ((div_le_iff₀' hε).mp hL) (Nat.cast_nonneg _))

theorem prime_difference_iff_cut :
    smallOnEven (fun A => aggregate original A - aggregate primeRow A) ↔
    smallOnEven cofactorCut :=
  prime_difference_iff_cofactor.trans (small_iff_of_difference cofactor_gcd_small)

theorem two_bd_iff_prime_plus_cut :
    receiptStatement ↔ smallOnEven (fun A => aggregate primeRow A + cofactorCut A) := by
  refine two_bd_iff_prime_plus_cofactor.trans (small_iff_of_difference ?_)
  intro ε hε
  obtain ⟨N, hN⟩ := cofactor_gcd_small ε hε
  refine ⟨N, fun A hA he => ?_⟩
  simpa only [add_sub_add_left_eq_sub] using hN A hA he

theorem two_bd_iff_primeRow_of_cut (hc : smallOnEven cofactorCut) :
    receiptStatement ↔ smallOnEven (aggregate primeRow) :=
  two_bd_iff_primeRow_of_difference (prime_difference_iff_cut.mpr hc)

#print axioms cofactor_gcd_all_log
#print axioms integral_prime_cut_all_log
#print axioms prime_difference_iff_cut
#print axioms two_bd_iff_prime_plus_cut
#print axioms two_bd_iff_primeRow_of_cut

theorem cut_label_iff {A b e p w v : ℕ} (hA : 1 ≤ A)
    (hn : p*w*v ≤ A) (hp : p.Prime) (hpA : ¬p ∣ A) (hv : v.Prime) (hvA : ¬v ∣ A) :
    b ∣ A - p*w*v ∧ e ∣ (A - p*w*v)/b ↔ e.gcd A ∣ w ∧
      b * (e / e.gcd A) ∣ A / e.gcd A - p * (w / e.gcd A) * v := by
  rw [← cofactor_gcd_split hA hn hp hpA hv hvA]
  constructor
  · exact fun h => (Nat.dvd_div_iff_mul_dvd h.1).mp h.2
  · intro hd
    have hb := (dvd_mul_right b e).trans hd
    exact ⟨hb, (Nat.dvd_div_iff_mul_dvd hb).mpr hd⟩

theorem shortGcd_below_mark (C : ℝ) (hc : 0 < C) :
    ∀ᶠ A in atTop, ∀ p e : ℕ, aboveMark A p → shortGcd A e →
        C * Real.log (e.gcd A) ≤ Real.log p := by
  have hlog : Tendsto (fun A => Real.log (L A)) atTop atTop :=
    Real.tendsto_log_atTop.comp L_atTop
  filter_upwards [eventually_ge_atTop 2, hlog.eventually
    (eventually_ge_atTop (4 * C^2 * ((7:ℕ).factorial:ℝ)))] with A hA hl
  intro p e hm he
  have ha : (2:ℝ) ≤ A := by exact_mod_cast hA
  have hb := (Real.sqrt_le_iff.mp (le_of_lt hm))
  have hu : L A ≤ 4 * (Real.log p)^2 := by
    have h1 := Real.log_le_log (by positivity : 0 < (A : ℝ)+2)
      (show (A : ℝ)+2 ≤ 2*A by linarith)
    have h2 := Real.log_le_log (by norm_num : (0:ℝ)<2) (show (2:ℝ) ≤ 2*A by linarith)
    unfold L
    linarith [Real.log_two_gt_d9, hb.2]
  have hL := zero_lt_one.trans_le (one_L A)
  have hll : 0 < Real.log (L A) := lt_of_lt_of_le (by positivity) hl
  have hh : 4 * (C * (Real.log (L A))^3)^2 ≤ L A := by
    apply le_of_mul_le_mul_right _ hll
    calc
      _ = 4 * C^2 * Real.log (L A)^7 := by ring
      _ ≤ 4 * C^2 * (((7:ℕ).factorial:ℝ) * L A) :=
        mul_le_mul_of_nonneg_left (log_pow_factor (one_L A) 7) (by positivity)
      _ ≤ L A * Real.log (L A) := by
        rw [← mul_assoc, mul_comm (L A)]
        exact mul_le_mul_of_nonneg_right hl hL.le
  refine (mul_le_mul_of_nonneg_left he hc.le).trans ?_
  nlinarith [hb.1]

#print axioms cut_label_iff
#print axioms shortGcd_below_mark

end GoldbachCollab.MajorBridge
end
