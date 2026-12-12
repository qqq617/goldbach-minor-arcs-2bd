import UnmarkedRows

/-! Note 291. Open the marked left weight with a separated cofactor.
The comparison below is for the original integer cutoffs. -/
noncomputable section
open GoldbachB13Mid GoldbachCollab.Moments.A19 Finset Filter
open scoped Classical
namespace GoldbachCollab.MajorBridge

def aboveMark (A p : ℕ) : Prop := Real.sqrt (Real.log (2 * (A : ℝ))) < Real.log p

def marks (A a : ℕ) : Finset ℕ :=
  a.primeFactors.filter fun p => aboveMark A p ∧ p ≤ Y A

def crossMu (A p w : ℕ) : ℂ :=
  ∑ i ∈ Icc 1 (U A) with i ∣ w ∧ U A < p*i, (ArithmeticFunction.moebius i : ℂ)

def cofactorMu (A a : ℕ) : ℂ :=
  ∑ p ∈ marks A a, if p ∣ A then 0 else
     crossMu A p (a/p) / (((marks A (a/p)).card + 1 : ℕ) : ℂ)

def cofactorRow (A n a : ℕ) : ℂ :=
  if (n/a).Prime ∧ ¬ n/a ∣ A then cofactorMu A a * (Real.log (n/a : ℕ) : ℂ) else 0

def multiplesTo (A d : ℕ) : Finset ℕ := (Icc 1 (A/d)).image (fun t => d*t)

def markSquares (A : ℕ) : Finset ℕ :=
  ((Icc 1 A).filter (aboveMark A)).biUnion fun p => multiplesTo A (p*p)

def markShared (A : ℕ) : Finset ℕ :=
  (A.primeFactors.filter (aboveMark A)).biUnion fun p => multiplesTo A p

def markErrors (A : ℕ) : Finset ℕ := (GoldbachCollab.Moments.A19.bad A ∪ markShared A) ∪ markSquares A

theorem multiplesTo_mem {A n d : ℕ} (hn : 0 < n) (hna : n ≤ A) (hd : d ∣ n) :
    n ∈ multiplesTo A d := by
  have hd0 := Nat.pos_of_dvd_of_pos hd hn
  exact mem_image.mpr ⟨n/d, mem_Icc.mpr ⟨Nat.div_pos (Nat.le_of_dvd hn hd) hd0,
    Nat.div_le_div_right hna⟩, Nat.mul_div_cancel' hd⟩

theorem multiplesTo_card (A d : ℕ) : ((multiplesTo A d).card : ℝ) * d ≤ A := by
  have h : (multiplesTo A d).card ≤ A/d := by
    refine card_image_le.trans ?_
    rw [Nat.card_Icc, Nat.add_sub_cancel]
  have he : (multiplesTo A d).card * d ≤ A := by
    rw [mul_comm]
    exact (Nat.mul_le_mul_left d h).trans (Nat.mul_div_le _ _)
  exact_mod_cast he

theorem mark_large (j : ℕ) :
    ∀ᶠ A in atTop, ∀ p : ℕ, 1 ≤ p → aboveMark A p → L A ^ j ≤ p := by
  let k := 2 * (j+1)
  filter_upwards [eventually_ge_atTop 2,
    L_atTop.eventually (eventually_ge_atTop ((4:ℝ)^(j+1) * k.factorial))] with A hA hbig
  intro p hp hmark
  have ha : (2 : ℝ) ≤ A := by exact_mod_cast hA
  have hp1 : (1 : ℝ) ≤ p := by exact_mod_cast hp
  have hb := (Real.sqrt_le_iff.mp (le_of_lt hmark)).2
  have hu : L A ≤ 4 * (Real.log p)^2 := by
    have h1 := Real.log_le_log (by positivity : 0 < (A : ℝ)+2)
      (show (A : ℝ)+2 ≤ 2*A by linarith)
    have h2 := Real.log_le_log (by norm_num : (0:ℝ)<2) (show (2:ℝ) ≤ 2*A by linarith)
    unfold L
    linarith [Real.log_two_gt_d9]
  have hL := zero_lt_one.trans_le (one_L A)
  apply le_of_mul_le_mul_right _ hL
  calc
    _ = L A ^ (j+1) := (pow_succ _ _).symm
    _ ≤ (4 * (Real.log p)^2)^(j+1) := pow_le_pow_left₀ hL.le hu _
    _ = 4^(j+1) * (Real.log p)^k := by rw [mul_pow, ← pow_mul]
    _ ≤ 4^(j+1) * ((k.factorial:ℝ) * p) :=
      mul_le_mul_of_nonneg_left (log_pow_factor hp1 k) (by positivity)
    _ ≤ (p:ℝ) * L A := by
      rw [← mul_assoc, mul_comm (p:ℝ)]
      exact mul_le_mul_of_nonneg_right hbig (Nat.cast_nonneg _)

theorem mark_squares_card {A : ℕ} (hA : 1 ≤ A) {R : ℝ} (hr : 0 ≤ R)
    (h : ∀ p : ℕ, 1 ≤ p → aboveMark A p → R ≤ p) :
    ((markSquares A).card : ℝ) * R ≤ A * L A := by
  let s := (Icc 1 A).filter (aboveMark A)
  have hc : (markSquares A).card ≤ ∑ p ∈ s, (multiplesTo A (p*p)).card :=
    card_biUnion_le
  refine (mul_le_mul_of_nonneg_right (Nat.cast_le.mpr hc) hr).trans ?_
  rw [Nat.cast_sum, sum_mul]
  have hh := mul_le_mul_of_nonneg_left (harmonic_le_L hA (le_refl A))
    (Nat.cast_nonneg (α:=ℝ) A)
  rw [mul_sum] at hh
  refine le_trans (b := ∑ p ∈ s, (A:ℝ) * (p:ℝ)⁻¹) (sum_le_sum ?_)
    ((sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (by intros; positivity)).trans hh)
  intro p hp
  obtain ⟨hi, ht⟩ := mem_filter.mp hp
  have hp1 := (mem_Icc.mp hi).1
  rw [← div_eq_mul_inv, le_div_iff₀ (by positivity)]
  refine le_trans (mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_left (h p hp1 ht) (Nat.cast_nonneg _)) (Nat.cast_nonneg _)) ?_
  rw [mul_assoc, ← Nat.cast_mul]
  exact multiplesTo_card A (p*p)

theorem mark_log_card_bound {A : ℕ} (hA : 1 ≤ A) :
    (Nat.log 2 A : ℝ) ≤ 2 * L A := by
  have ha : (1:ℝ) ≤ A := by exact_mod_cast hA
  have hl : Real.log A ≤ L A :=
    (Real.log_le_log (zero_lt_one.trans_le ha) (show (A:ℝ) ≤ (A:ℝ)+2 by linarith)).trans
      (le_add_of_nonneg_left zero_le_one)
  have hL := zero_lt_one.trans_le (one_L A)
  apply (natlog_real hA).trans
  rw [div_le_iff₀ (Real.log_pos (by norm_num : (1:ℝ) < 2))]
  nlinarith [Real.log_two_gt_d9]

theorem mark_shared_card {A : ℕ} (hA : 1 ≤ A) {R : ℝ} (hr : 0 ≤ R)
    (h : ∀ p : ℕ, 1 ≤ p → aboveMark A p → R ≤ p) :
    ((markShared A).card : ℝ) * R ≤ 2 * (A:ℝ) * L A := by
  let s := A.primeFactors.filter (aboveMark A)
  have hc : (markShared A).card ≤ ∑ p ∈ s, (multiplesTo A p).card := card_biUnion_le
  refine (mul_le_mul_of_nonneg_right (Nat.cast_le.mpr hc) hr).trans ?_
  rw [Nat.cast_sum, sum_mul]
  calc
    _ ≤ ∑ _p ∈ s, (A:ℝ) := by
      apply sum_le_sum
      intro p hp
      obtain ⟨hp', ht⟩ := mem_filter.mp hp
      exact (mul_le_mul_of_nonneg_left (h p (Nat.prime_of_mem_primeFactors hp').pos ht)
        (Nat.cast_nonneg _)).trans (multiplesTo_card _ _)
    _ ≤ (2 * L A) * A := by
      rw [sum_const, nsmul_eq_mul]
      have hs : s.card ≤ Nat.log 2 A :=
        (card_le_card (filter_subset _ _)).trans (card_primes hA le_rfl)
      exact mul_le_mul_of_nonneg_right ((Nat.cast_le.mpr hs).trans (mark_log_card_bound hA))
        (Nat.cast_nonneg _)
    _ = _ := by ring

theorem mark_errors_card (j : ℕ) :
    ∀ᶠ A in atTop, ((markErrors A).card : ℝ) * L A ^ j ≤ 4 * (A:ℝ) * L A := by
  have hpow := power_log_any (p:=7/8) (t:=0) (a:=0) (b:=j) (by norm_num)
    (D:=1) le_rfl (K:=4) (by norm_num) (e:=1) (by norm_num)
  filter_upwards [eventually_ge_atTop 1, mark_large j, hpow] with A hA h hp
  have hL := zero_lt_one.trans_le (one_L A)
  have hr := (pow_pos hL j).le
  simp only [pow_zero, one_mul, mul_one] at hp
  have hb : ((GoldbachCollab.Moments.A19.bad A).card:ℝ) * L A ^ j ≤ A * L A := by
    have hc := (card_bad hA).trans
      (mul_le_mul_of_nonneg_left (mark_log_card_bound hA) (by positivity))
    exact (mul_le_mul_of_nonneg_right hc hr).trans (by
      convert mul_le_mul_of_nonneg_right hp hL.le using 1
      ring)
  have hc : (markErrors A).card ≤ (GoldbachCollab.Moments.A19.bad A).card + (markShared A).card + (markSquares A).card :=
    (card_union_le _ _).trans (Nat.add_le_add_right (card_union_le _ _) _)
  have hc' := mul_le_mul_of_nonneg_right (Nat.cast_le.mpr hc) hr
  rw [Nat.cast_add, Nat.cast_add, add_mul, add_mul] at hc'
  linarith [mark_squares_card hA hr h, mark_shared_card hA hr h]

theorem marks_nonempty_iff (A a : ℕ) : (marks A a).Nonempty ↔ Marked A a := by
  constructor
  · rintro ⟨p,hp⟩
    exact ⟨p, (mem_filter.mp hp).1, (mem_filter.mp hp).2⟩
  · rintro ⟨p,hp,h⟩
    exact ⟨p, mem_filter.mpr ⟨hp, h⟩⟩

theorem marks_insert {A a p : ℕ} (hp : p ∈ marks A a) :
    marks A a = insert p (marks A (a/p)) := by
  obtain ⟨hp', hcut⟩ := mem_filter.mp hp
  obtain ⟨hpp, hpa, ha⟩ := Nat.mem_primeFactors.mp hp'
  have hw := Nat.pos_of_dvd_of_pos (Nat.div_dvd_of_dvd hpa) (Nat.pos_of_ne_zero ha)
  have he : a.primeFactors = insert p (a/p).primeFactors := by
    calc
      _ = (p * (a/p)).primeFactors := congrArg Nat.primeFactors (Nat.mul_div_cancel' hpa).symm
      _ = _ := by rw [Nat.primeFactors_mul hpp.ne_zero hw.ne', hpp.primeFactors]; simp
  unfold marks
  rw [he, filter_insert, ite_eq_left hcut]

theorem crossMu_bound (A p : ℕ) {w : ℕ} (hw : 0 < w) :
    ‖crossMu A p w‖ ≤ tau w := by
  have hs : (Icc 1 (U A)).filter (fun i => i ∣ w ∧ U A < p*i) ⊆ w.divisors :=
    fun _ h => Nat.mem_divisors.mpr ⟨(mem_filter.mp h).2.1, hw.ne'⟩
  have hb (d : ℕ) : ‖(ArithmeticFunction.moebius d : ℂ)‖ ≤ (1:ℝ) := by
    have he : ((mob d : ℝ) : ℂ) = (ArithmeticFunction.moebius d : ℂ) := by simp [mob]
    rw [← he, Complex.norm_real, Real.norm_eq_abs]
    exact mob_le d
  unfold crossMu
  refine (norm_sum_le _ _).trans ((sum_le_sum (fun i _ => hb i)).trans ?_)
  rw [sum_const, nsmul_eq_mul, mul_one]
  exact Nat.cast_le.mpr (card_le_card hs)

theorem cofactorMu_bound (A a : ℕ) : ‖cofactorMu A a‖ ≤ tau a := by
  by_cases hm : (marks A a).Nonempty
  · have hcard : 0 < ((marks A a).card : ℝ) := by exact_mod_cast card_pos.mpr hm
    unfold cofactorMu
    refine (norm_sum_le _ _).trans ?_
    calc
      _ ≤ ∑ _p ∈ marks A a, tau a / (marks A a).card := by
        apply sum_le_sum
        intro p hp
        have hpa := (Nat.mem_primeFactors.mp (mem_filter.mp hp).1).2
        have hw := Nat.div_dvd_of_dvd hpa.1
        have ha := Nat.pos_of_ne_zero hpa.2
        have hc : (marks A a).card ≤ (marks A (a/p)).card + 1 := by
          rw [marks_insert hp]
          exact card_insert_le _ _
        split
        · rw [norm_zero]
          exact div_nonneg (tau_nonneg a) hcard.le
        · rw [norm_div, Complex.norm_natCast]
          exact (div_le_div_of_nonneg_right
            ((crossMu_bound _ _ (Nat.pos_of_dvd_of_pos hw ha)).trans (tau_dvd hw ha))
            (Nat.cast_nonneg _)).trans
            (div_le_div_of_nonneg_left (tau_nonneg a) hcard (Nat.cast_le.mpr hc))
      _ = tau a := by rw [sum_const, nsmul_eq_mul, mul_div_cancel₀ _ hcard.ne']
  · rw [cofactorMu, not_nonempty_iff_eq_empty.mp hm, sum_empty, norm_zero]
    exact tau_nonneg _

theorem cofactorMu_clean {A n a : ℕ} (hA : 1 ≤ A) (hn : 0 < n) (hnA : n ≤ A)
    (ha : a ∣ n) (hgood : n ∉ markErrors A) (hm : Marked A a) :
    cofactorMu A a = muPrefix A a := by
  have hne := (marks_nonempty_iff A a).mpr hm
  have hcard : ((marks A a).card : ℂ) ≠ 0 := by exact_mod_cast (card_pos.mpr hne).ne'
  unfold cofactorMu
  calc
    _ = ∑ _p ∈ marks A a, muPrefix A a / (marks A a).card := by
      apply sum_congr rfl
      intro p hp
      obtain ⟨hpf, hcut, _⟩ := mem_filter.mp hp
      obtain ⟨hpp, hpa, _⟩ := Nat.mem_primeFactors.mp hpf
      have hpn := hpa.trans ha
      have hNA : ¬p ∣ A := by
        intro hdiv
        apply hgood
        apply mem_union.mpr
        left
        apply mem_union.mpr
        right
        exact mem_biUnion.mpr ⟨p, mem_filter.mpr
          ⟨Nat.mem_primeFactors.mpr ⟨hpp, hdiv, by omega⟩, hcut⟩,
          multiplesTo_mem hn hnA hpn⟩
      have hwp : ¬p ∣ a/p := by
        intro hd
        apply hgood
        apply mem_union.mpr
        right
        exact mem_biUnion.mpr ⟨p, mem_filter.mpr
          ⟨mem_Icc.mpr ⟨hpp.pos, (Nat.le_of_dvd hn hpn).trans hnA⟩, hcut⟩,
          multiplesTo_mem hn hnA (((Nat.dvd_div_iff_mul_dvd hpa).mp hd).trans ha)⟩
      have hnm : p ∉ marks A (a/p) := fun h =>
        hwp (Nat.mem_primeFactors.mp (mem_filter.mp h).1).2.1
      have hc : (marks A a).card = (marks A (a/p)).card + 1 := by
        rw [marks_insert hp, card_insert_of_notMem hnm]
      have he : muPrefix A a = crossMu A p (a/p) := by
        simpa only [crossMu, Nat.mul_div_cancel' hpa] using prefix_at_simple_prime hpp hwp A
      rw [ite_eq_right hNA, ← hc, ← he]
    _ = _ := by rw [sum_const, nsmul_eq_mul, mul_div_cancel₀ _ hcard]

theorem marked_v_clean {A n a : ℕ} (hA : 1 ≤ A) (hn : n ≤ A)
    (ha : a ∈ left A n) (hgood : n ∉ markErrors A)
    (hv : ArithmeticFunction.vonMangoldt (n/a) ≠ 0) :
    (n/a).Prime ∧ ¬n/a ∣ A := by
  have hbad : n ∉ GoldbachCollab.Moments.A19.bad A := fun h => hgood (mem_union.mpr (Or.inl (mem_union.mpr (Or.inl h))))
  obtain ⟨hdiv, hu, haX, hvu⟩ := mem_filter.mp ha
  have hid := Nat.mul_div_cancel' (Nat.mem_divisors.mp hdiv).1
  have ha0 : 0 < a := by omega
  have hp : (n/a).Prime := by
    by_contra hnp
    obtain ⟨p,k,hp',hk,hpk⟩ :=
      (isPrimePow_nat_iff _).mp (ArithmeticFunction.vonMangoldt_ne_zero_iff.mp hv)
    have h2 : 2 ≤ k := by
      by_contra h
      rw [show k = 1 by omega, pow_one] at hpk
      exact hnp (hpk ▸ hp')
    have hh : p^k ≤ A := hpk.trans_le ((Nat.div_le_self _ _).trans hn)
    have hs := Nat.le_sqrt'.mpr ((Nat.pow_le_pow_right hp'.pos h2).trans hh)
    have hl := Nat.le_log_of_pow_le (by decide : 1 < 2)
      ((Nat.pow_le_pow_left hp'.two_le k).trans hh)
    apply hbad
    apply mem_union.mpr
    left
    exact mem_image.mpr ⟨(a,p,k), mem_product.mpr
      ⟨mem_Icc.mpr ⟨ha0,haX⟩, mem_product.mpr
        ⟨mem_Icc.mpr ⟨hp'.pos,hs⟩, mem_Icc.mpr ⟨hk,hl⟩⟩⟩, by dsimp; rw [hpk, hid]⟩
  refine ⟨hp, fun h => hbad ?_⟩
  have hx : X A ≤ powerFloor A (7/8) :=
    Nat.floor_mono (Real.rpow_le_rpow_of_exponent_le (by exact_mod_cast hA)
      (by norm_num : (1/4:ℝ) ≤ 7/8))
  apply mem_union.mpr
  right
  exact mem_image.mpr ⟨(n/a,a), mem_product.mpr ⟨Nat.mem_primeFactors.mpr
    ⟨hp,h,by omega⟩, mem_Icc.mpr ⟨ha0, haX.trans hx⟩⟩, by dsimp; rw [mul_comm, hid]⟩

theorem marked_cofactor_eq {A n a : ℕ} (hA : 1 ≤ A) (hn : 0 < n) (hnA : n ≤ A)
    (ha : a ∈ left A n) (hgood : n ∉ markErrors A) :
    markedRow A n a = cofactorRow A n a := by
  by_cases hm : Marked A a
  · have he := cofactorMu_clean hA hn hnA
      (Nat.mem_divisors.mp (mem_filter.mp ha).1).1 hgood hm
    unfold markedRow original cofactorRow
    rw [ite_eq_left hm, he]
    split
    next h => rw [ArithmeticFunction.vonMangoldt_apply_prime h.1]
    next h =>
      have hv := not_ne_iff.mp (mt (marked_v_clean hA hnA ha hgood) h)
      rw [hv, Complex.ofReal_zero, mul_zero]
  · have he : marks A a = ∅ :=
      not_nonempty_iff_eq_empty.mp (mt (marks_nonempty_iff A a).mp hm)
    simp [markedRow, hm, cofactorRow, cofactorMu, he]

theorem cofactorRow_bound {A n a : ℕ} (hn : 0 < n) (hnA : n ≤ A) (ha : a ∣ n) :
    ‖cofactorRow A n a‖ ≤ tau n * L A := by
  unfold cofactorRow
  split
  next h =>
    have hv := Nat.div_dvd_of_dvd ha
    have h1 := Nat.pos_of_dvd_of_pos hv hn
    have h2 := (Nat.le_of_dvd hn hv).trans hnA
    have h3 : ((n/a:ℕ):ℝ) ≤ (A:ℝ) + 2 := (Nat.cast_le.mpr h2).trans (by linarith)
    rw [norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg
      (Real.log_nonneg (by exact_mod_cast h.1.pos))]
    exact mul_le_mul ((cofactorMu_bound A a).trans (tau_dvd ha hn))
      ((Real.log_le_log (by positivity) h3).trans (le_add_of_nonneg_left zero_le_one))
      (Real.log_nonneg (by exact_mod_cast h.1.pos)) (tau_nonneg _)
  next =>
    rw [norm_zero]
    exact mul_nonneg (tau_nonneg n) (zero_le_one.trans (one_L A))

def rowChange (A n : ℕ) : ℂ :=
  ((∑ a ∈ left A n, markedRow A n a) - ∑ a ∈ left A n, cofactorRow A n a) * right A n

theorem rowChange_abs {A n : ℕ} (hn : 0 < n) (hnA : n < A) :
    ‖rowChange A n‖ ≤ 2 * tau n ^ 2 * tau (A-n) ^ 2 * L A ^ 2 := by
  have hL := zero_le_one.trans (one_L A)
  have hb : ‖∑ a ∈ left A n, markedRow A n a‖ ≤ tau n ^ 2 * L A := by
    apply divisor_sum_bound (filter_subset _ _)
    intro a ha
    have hd := (Nat.mem_divisors.mp (mem_filter.mp ha).1).1
    unfold markedRow
    split
    · exact paired_divisor_bound hn hnA.le hd (Nat.div_dvd_of_dvd hd)
    · rw [norm_zero]
      exact mul_nonneg (tau_nonneg _) hL
  have hc : ‖∑ a ∈ left A n, cofactorRow A n a‖ ≤ tau n ^ 2 * L A :=
    divisor_sum_bound (filter_subset _ _) fun _ ha =>
      cofactorRow_bound hn hnA.le (Nat.mem_divisors.mp (mem_filter.mp ha).1).1
  unfold rowChange
  rw [norm_mul]
  refine (mul_le_mul ((norm_sub_le _ _).trans (add_le_add hb hc)) (original_right_bound hnA)
    (norm_nonneg _) (by positivity)).trans_eq ?_
  ring

theorem three_factor_fifth {x y r : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) (hr : 0 ≤ r) :
    r * x^2 * y^2 ≤ x^5 + y^5 + r^5 := by
  rcases le_total r x with h|h
  · calc
      _ ≤ x * x^2 * y^2 := by gcongr
      _ = x^3 * y^2 := by ring
      _ ≤ _ := (tau_product_fifth hx hy).trans (le_add_of_nonneg_right (by positivity))
  rcases le_total r y with h'|h'
  · calc
      _ ≤ y * x^2 * y^2 := by gcongr
      _ = y^3 * x^2 := by ring
      _ ≤ _ := by
        rw [add_comm (x^5)]
        exact (tau_product_fifth hy hx).trans (le_add_of_nonneg_right (by positivity))
  · calc
      _ ≤ r * r^2 * r^2 := by gcongr
      _ = r^5 := by ring
      _ ≤ _ := le_add_of_nonneg_left (by positivity)

theorem rowChange_scaled (J : ℕ) {A n : ℕ} (hn : 0 < n) (hnA : n < A) :
    ‖rowChange A n‖ * L A ^ (J+32) ≤
      2 * ((tau n ^ 5 + tau (A-n) ^ 5) +
        if n ∈ markErrors A then L A ^ ((J+34)*5) else 0) := by
  have hL := zero_lt_one.trans_le (one_L A)
  have hx := tau_nonneg n
  have hy := tau_nonneg (A-n)
  split
  next =>
    rw [pow_mul]
    refine (mul_le_mul_of_nonneg_right (rowChange_abs hn hnA) (by positivity)).trans ?_
    calc
      _ = 2 * (L A ^ (J+34) * tau n ^ 2 * tau (A-n) ^ 2) := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_left (three_factor_fifth hx hy (by positivity)) (by norm_num)
  next hg =>
    have he : (∑ a ∈ left A n, markedRow A n a) = ∑ a ∈ left A n, cofactorRow A n a :=
      sum_congr rfl fun _ ha => marked_cofactor_eq (by omega) hn hnA.le ha hg
    rw [rowChange, he, sub_self, zero_mul, norm_zero, zero_mul]
    positivity

theorem markErrors_sum_bound (A j : ℕ) :
    (∑ n ∈ Ioo (edge A) (A-edge A),
      if n ∈ markErrors A then L A ^ j else 0) ≤ ((markErrors A).card:ℝ) * L A ^ j := by
  have hL := zero_lt_one.trans_le (one_L A)
  rw [← sum_filter, sum_const, nsmul_eq_mul]
  exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (card_le_card
    (fun _ h => (mem_filter.mp h).2))) (by positivity)

theorem marked_cofactor_all_log (J : ℕ) :
    ∀ᶠ A in atTop, ‖aggregate markedRow A - aggregate cofactorRow A‖ * L A ^ J ≤
      12 * (A:ℝ) := by
  filter_upwards [eventually_ge_atTop 1, mark_errors_card ((J+34)*5)] with A hA hcard
  have hL := zero_lt_one.trans_le (one_L A)
  have hid : aggregate markedRow A - aggregate cofactorRow A =
      ∑ n ∈ Ioo (edge A) (A-edge A), rowChange A n := by
    unfold aggregate rowChange
    simp only [sub_mul, sum_sub_distrib]
  apply le_of_mul_le_mul_right _ (pow_pos hL 32)
  rw [mul_assoc, ← pow_add, hid]
  refine le_trans (mul_le_mul_of_nonneg_right (norm_sum_le _ _) (by positivity)) ?_
  rw [sum_mul]
  have ht : ∀ n ∈ Ioo (edge A) (A-edge A), 0 < n ∧ n < A := by
    intro n hn
    obtain ⟨h1,h2⟩ := mem_Ioo.mp hn
    omega
  refine le_trans (sum_le_sum fun n hn =>
    rowChange_scaled J (ht n hn).1 (ht n hn).2) ?_
  rw [← mul_sum, sum_add_distrib]
  have hbound := (markErrors_sum_bound _ _).trans hcard
  have hpow : 4 * (A:ℝ) * L A ≤ 4 * (A:ℝ) * L A ^ 32 :=
    mul_le_mul_of_nonneg_left (le_self_pow₀ (one_L A) (by decide)) (by positivity)
  linarith [reflected_fifth hA]

theorem integral_prime_cofactor_all_log (J : ℕ) :
    ∀ᶠ A in atTop,
      ‖originalIntegral A - (aggregate primeRow A + aggregate cofactorRow A)‖ * L A ^ J ≤
        16 * (A : ℝ) := by
  filter_upwards [integral_prime_marked_all_log J, marked_cofactor_all_log J] with A hi hm
  have hid : originalIntegral A - (aggregate primeRow A + aggregate cofactorRow A) =
      originalIntegral A - (aggregate primeRow A + aggregate markedRow A) +
      (aggregate markedRow A - aggregate cofactorRow A) := by ring
  have hL := zero_lt_one.trans_le (one_L A)
  rw [hid]
  refine le_trans (mul_le_mul_of_nonneg_right (norm_add_le _ _) (pow_pos hL J).le) ?_
  rw [add_mul]
  linarith

theorem marked_cofactor_small :
    smallOnEven (fun A => aggregate markedRow A - aggregate cofactorRow A) := by
  intro ε hε
  obtain ⟨N, hN⟩ := eventually_atTop.1 ((marked_cofactor_all_log 1).and
    (L_atTop.eventually (eventually_ge_atTop (12/ε))))
  refine ⟨N, fun A hA _ => ?_⟩
  obtain ⟨hb, hL⟩ := hN A hA
  rw [pow_one] at hb
  refine (Complex.abs_re_le_norm _).trans ?_
  apply le_of_mul_le_mul_right _ (zero_lt_one.trans_le (one_L A))
  rw [mul_right_comm ε]
  exact hb.trans (mul_le_mul_of_nonneg_right ((div_le_iff₀' hε).mp hL) (Nat.cast_nonneg _))

theorem prime_difference_iff_cofactor :
    smallOnEven (fun A => aggregate original A - aggregate primeRow A) ↔
    smallOnEven (aggregate cofactorRow) :=
  prime_difference_iff_marked.trans (small_iff_of_difference marked_cofactor_small)

theorem two_bd_iff_prime_plus_cofactor :
    receiptStatement ↔ smallOnEven (fun A => aggregate primeRow A + aggregate cofactorRow A) := by
  refine two_bd_iff_prime_plus_marked.trans (small_iff_of_difference ?_)
  intro ε hε
  obtain ⟨N, hN⟩ := marked_cofactor_small ε hε
  refine ⟨N, fun A hA he => ?_⟩
  simpa only [add_sub_add_left_eq_sub] using hN A hA he

theorem two_bd_iff_primeRow_of_cofactor (hc : smallOnEven (aggregate cofactorRow)) :
    receiptStatement ↔ smallOnEven (aggregate primeRow) :=
  two_bd_iff_primeRow_of_difference (prime_difference_iff_cofactor.mpr hc)

theorem cofactor_gcd_coprime {A e : ℕ} (he : Squarefree e) :
    (e / e.gcd A).Coprime A := by
  have hde := Nat.gcd_dvd_left e A
  have hs : Squarefree (e.gcd A * (e / e.gcd A)) := by rw [Nat.mul_div_cancel' hde]; exact he
  have hc := Nat.coprime_of_squarefree_mul hs
  apply Nat.coprime_of_dvd
  intro p hp h1 h2
  have h3 := Nat.dvd_gcd (h1.trans (Nat.div_dvd_of_dvd hde)) h2
  exact hp.ne_one (Nat.eq_one_of_dvd_coprimes hc h3 h1)

/-- Cancel the full common factor of e and A. The quotient remains coprime
to A, including when e and A have repeated factors in common on the A side. -/
theorem cofactor_gcd_split {A b e p w v : ℕ} (hA : 1 ≤ A)
    (hn : p*w*v ≤ A) (hp : p.Prime) (hpA : ¬p ∣ A)
    (hv : v.Prime) (hvA : ¬v ∣ A) :
    b*e ∣ A - p*w*v ↔ e.gcd A ∣ w ∧
      b * (e / e.gcd A) ∣ A / e.gcd A - p * (w / e.gcd A) * v := by
  let g := e.gcd A
  have hga : g ∣ A := Nat.gcd_dvd_right _ _
  have hge : g ∣ e := Nat.gcd_dvd_left _ _
  have hg := Nat.pos_of_dvd_of_pos hga hA
  have hiff (hw : g ∣ w) :
      b*e ∣ A - p*w*v ↔ b * (e/g) ∣ A/g - p * (w/g) * v := by
    refine Iff.trans ?_ (Nat.mul_dvd_mul_iff_left hg)
    rw [Nat.mul_sub_left_distrib]
    have h1 : g * (b * (e/g)) = b * e := by rw [mul_left_comm, Nat.mul_div_cancel' hge]
    have h2 : g * (p * (w/g) * v) = p*w*v := by
      rw [← mul_assoc, mul_left_comm g p, Nat.mul_div_cancel' hw]
    rw [h1, h2, Nat.mul_div_cancel' hga]
  constructor
  · intro hd
    have hgn : g ∣ p*w*v := by
      have hd' : g ∣ A - p*w*v := (hge.trans (dvd_mul_left e b)).trans hd
      simpa only [Nat.sub_sub_self hn] using Nat.dvd_sub hga hd'
    have hgv : g.Coprime v := (hv.coprime_iff_not_dvd.mpr fun h => hvA (h.trans hga)).symm
    have hgp : g.Coprime p := (hp.coprime_iff_not_dvd.mpr fun h => hpA (h.trans hga)).symm
    have hw := hgp.dvd_of_dvd_mul_left (hgv.dvd_of_dvd_mul_right hgn)
    exact ⟨hw, (hiff hw).mp hd⟩
  · exact fun h => (hiff h.1).mpr h.2

#print axioms cofactor_gcd_split
#print axioms marked_cofactor_all_log
#print axioms integral_prime_cofactor_all_log
#print axioms two_bd_iff_prime_plus_cofactor
#print axioms two_bd_iff_primeRow_of_cofactor

end GoldbachCollab.MajorBridge
end
