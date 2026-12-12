import LowConclusion

/-! A single-row estimate with a reciprocal modulus. Use it to exclude large
common factors, without splitting any of the original inner rows. -/

noncomputable section
open Finset Filter
open B13BilateralVaughanReductionProof DyadicMixedB4EnergyTail
open scoped Classical
namespace GoldbachB13Mid
namespace Low

theorem multiple_count {n d : ℕ} (hd : 0 < d) :
    (((Ioc 0 (n-1)).filter fun m => d ∣ n-m).card : ℝ) ≤ (n : ℝ)/d := by
  let P := (Ioc 0 (n-1)).filter fun m => d ∣ n-m
  let f (m : ℕ) := (n-m)/d
  have hf (m : ℕ) (hm : m ∈ P) : f m * d = n-m := Nat.div_mul_cancel (mem_filter.mp hm).2
  have hmN (m : ℕ) (hm : m ∈ P) : m < n := by
    obtain ⟨hm0,hmu⟩ := mem_Ioc.mp (mem_filter.mp hm).1
    omega
  have hi : Set.InjOn f (P : Set ℕ) := by
    intro a ha b hb he
    have ha' := hf a ha
    have hb' := hf b hb
    have haN := hmN a ha
    have hbN := hmN b hb
    rw [he] at ha'
    omega
  have hs : P.image f ⊆ Icc 1 (n/d) := by
    intro t ht
    obtain ⟨m,hm,rfl⟩ := mem_image.mp ht
    have h1 := Nat.le_of_dvd (Nat.sub_pos_of_lt (hmN m hm)) (mem_filter.mp hm).2
    exact mem_Icc.mpr ⟨Nat.div_pos h1 hd, Nat.div_le_div_right (Nat.sub_le ..)⟩
  have hc : P.card ≤ n/d :=
    (card_image_of_injOn hi).symm.trans_le ((card_le_card hs).trans_eq (by rw [Nat.card_Icc, Nat.add_sub_cancel]))
  exact (Nat.cast_le.mpr hc).trans Nat.cast_div_le

theorem kernel_mass {n : ℕ} (hn : 1 ≤ n) {i : Item} (hi : i ∈ largeStepItems n) :
    ∑ m ∈ Ioc 0 (n-1), ‖primeDivisorReciprocalKernel i.1 i.2 (n-m)‖ ≤
      2 * (n : ℝ) / itemStep i := by
  let P := Ioc 0 (n-1)
  have hp := (largeStepItem_data hi).1.2.2.1
  have hd := (largeStepItem_data hi).2.1
  have hdb : i.2 < i.1 := ((largeStepItem_data hi).2.2.trans
    (floorPow_mono hn (by norm_num : (1/16 : ℝ) ≤ 111/256))).trans_lt (largeStepItem_data hi).1.1
  have hCo : i.2.Coprime i.1 := (hp.coprime_iff_not_dvd.mpr
    (fun h => hdb.not_ge (Nat.le_of_dvd hd h))).symm
  have he (x : ℕ) : primeDivisorReciprocalKernel i.1 i.2 x =
      (if itemStep i ∣ x then (1 : ℂ) else 0) - (if i.2 ∣ x then (i.1 : ℂ)⁻¹ else 0) := by
    have hI : itemStep i ∣ x ↔ i.2 ∣ x ∧ i.1 ∣ x :=
      ⟨fun h => ⟨(dvd_mul_right i.2 i.1).trans h, (dvd_mul_left i.1 i.2).trans h⟩,
        fun h => hCo.mul_dvd_of_dvd_of_dvd h.1 h.2⟩
    by_cases h : i.2 ∣ x <;> simp [primeDivisorReciprocalKernel,hI,h]
  calc
    _ ≤ ∑ m ∈ P, ((if itemStep i ∣ n-m then (1 : ℝ) else 0) +
        (if i.2 ∣ n-m then (i.1 : ℝ)⁻¹ else 0)) := by
      refine sum_le_sum fun m _ => ?_
      rw [he]
      refine (norm_sub_le ..).trans_eq ?_
      split_ifs <;> simp
    _ ≤ (n : ℝ)/itemStep i + (n : ℝ)/i.2 * (i.1 : ℝ)⁻¹ := by
      rw [sum_add_distrib, ← sum_filter, ← sum_filter, sum_const, sum_const, nsmul_eq_mul, nsmul_eq_mul,
        mul_one]
      exact add_le_add (multiple_count (largeStepItem_positive hi))
        (mul_le_mul_of_nonneg_right (multiple_count hd) (by positivity))
    _ = _ := by rw [itemStep, Nat.cast_mul]; simp only [div_eq_mul_inv, mul_inv_rev]; ring

theorem kept_convolution {n p : ℕ} (hp : p ≤ n) (i : Item) (a : ℕ)
    (keep : Item → ℕ → ℕ → Prop) {T : ℝ} (hT : 0 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T) :
    ‖(((longPrimeShiftKeptCofactorCoefficient n i a keep * ArithmeticFunction.zeta :
        ArithmeticFunction ℝ) p) : ℂ)‖ ≤ T^2 * logBudget n := by
  have hL := zero_le_one.trans (one_le_logBudget n)
  rw [ArithmeticFunction.coe_mul_zeta_apply, Complex.ofReal_sum]
  calc
    _ ≤ ∑ _c ∈ p.divisors, T * logBudget n := by
      refine (norm_sum_le ..).trans (sum_le_sum fun c hc => ?_)
      have hcn := (Nat.le_of_dvd (Nat.pos_of_ne_zero (Nat.mem_divisors.mp hc).2) (Nat.dvd_of_mem_divisors hc)).trans hp
      have he : longPrimeShiftKeptCofactorCoefficient n i a keep c =
          if c ∈ (longPrimeShiftCompatibleCofactors n i a).filter (keep i a)
          then typeIIFixedConvolutionCoefficient n c else (0 : ℝ) := rfl
      rw [he]
      split
      · exact norm_cWeight hcn (hDiv _ hcn)
      · rw [Complex.ofReal_zero, norm_zero]
        positivity
    _ ≤ T * (T * logBudget n) := by
      rw [sum_const, nsmul_eq_mul]
      exact mul_le_mul_of_nonneg_right (hDiv p hp) (by positivity)
    _ = _ := by ring

theorem singleton_point {n m : ℕ} (hn : 1 ≤ n) (hm : 0 < m) (hmn : m ≤ n)
    {i : Item} (hi : i ∈ largeStepItems n) (keep : Item → ℕ → ℕ → Prop)
    {T : ℝ} (hT : 0 ≤ T) (hDiv : ∀ r ≤ n, (r.divisors.card : ℝ) ≤ T) :
    ‖longPrimeShiftReciprocalPoint n {i} keep m‖ ≤
      T^4 * logBudget n ^ 2 * ‖primeDivisorReciprocalKernel i.1 i.2 (n-m)‖ := by
  let A := (leftDivisors n).filter fun a => i.2.gcd n ∣ a ∧ a ∣ m
  have hL := zero_le_one.trans (one_le_logBudget n)
  have hs : A ⊆ m.divisors := fun _ ha => Nat.mem_divisors.mpr ⟨(mem_filter.mp ha).2.2,hm.ne'⟩
  have hc : (A.card : ℝ) ≤ T := (Nat.cast_le.mpr (card_le_card hs)).trans (hDiv m hmn)
  rw [longPrimeShiftReciprocalPoint, sum_singleton, norm_mul, norm_mul]
  apply mul_le_mul_of_nonneg_right _ (norm_nonneg _)
  have hEach (a : ℕ) (ha : a ∈ A) :
      ‖leftDivisorWeight n a * (((longPrimeShiftKeptCofactorCoefficient n i a keep *
        ArithmeticFunction.zeta : ArithmeticFunction ℝ) (m/a)) : ℂ)‖ ≤ T * (T^2 * logBudget n) := by
    have haN := (Nat.le_of_dvd hm (Nat.dvd_of_mem_divisors (hs ha))).trans hmn
    rw [norm_mul]
    exact mul_le_mul ((left_norm n a).trans (hDiv _ haN))
      (kept_convolution ((Nat.div_le_self ..).trans hmn) i a keep hT hDiv) (norm_nonneg _) hT
  refine (mul_le_mul (item_norm hn hi) ((norm_sum_le ..).trans (sum_le_sum hEach))
    (norm_nonneg _) hL).trans ?_
  rw [sum_const, nsmul_eq_mul]
  exact (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right hc (by positivity)) hL).trans_eq (by ring)

theorem single_row {n : ℕ} (hn : 1 ≤ n) {i : Item} (hi : i ∈ largeStepItems n)
    (keep : Item → ℕ → ℕ → Prop) {T : ℝ} (hT : 0 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T) :
    ‖longPrimeShiftReciprocalWindowRows n {i} keep 0 (n-1)‖ ≤
      (2 * (n : ℝ) * T^4 * logBudget n ^ 2) / itemStep i := by
  rw [longPrimeShiftReciprocalWindowRows_eq_points n {i} keep 0 (n-1)
    (Nat.sub_le_sub_right (Nat.sub_le ..) _)]
  have he (m : ℕ) (hm : m ∈ Ioc 0 (n-1)) :=
    singleton_point hn (mem_Ioc.mp hm).1 ((mem_Ioc.mp hm).2.trans (Nat.sub_le ..)) hi keep hT hDiv
  refine (norm_sum_le ..).trans ((sum_le_sum he).trans ?_)
  rw [← mul_sum]
  exact (mul_le_mul_of_nonneg_left (kernel_mass hn hi)
    (by positivity : 0 ≤ T^4 * logBudget n ^ 2)).trans_eq (by ring)

end Low

theorem weighted_gcd_rows {n : ℕ} (hn : 1 ≤ n) {s : Finset (ℕ × ℕ)}
    (hs : s ⊆ largeStepItems n) (keep : (ℕ × ℕ) → ℕ → ℕ → Prop)
    {T : ℝ} (hT : 1 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T) :
    ∑ i ∈ s, (n.gcd (itemStep i) : ℝ) * ‖longPrimeShiftReciprocalWindowRows n {i} keep 0 (n-1)‖ ≤
      2 * (n : ℝ) * T^5 * logBudget n ^ 3 := by
  let C := 2 * (n : ℝ) * T^4 * logBudget n ^ 2
  let V := s.image itemStep
  have hT0 := zero_le_one.trans hT
  have hC : 0 ≤ C := by unfold C; positivity
  have hL := one_le_logBudget n
  have hv : V ⊆ Icc 1 n := by
    intro v h
    obtain ⟨i,hi,rfl⟩ := mem_image.mp h
    exact mem_Icc.mpr ⟨largeStepItem_positive (hs hi), Low.step_le_n hn (hs hi)⟩
  have hi : Set.InjOn itemStep (s : Set (ℕ × ℕ)) :=
    fun _ ha _ hb he => itemStep_injective_on_largeStepItems hn (hs ha) (hs hb) he
  have hG : (∑ q ∈ V, (q.gcd n : ℝ) / q) ≤ T * logBudget n :=
    (sum_le_sum_of_subset_of_nonneg hv (fun _ _ _ => by positivity)).trans
      ((Low.gcd_mean hn hL (Low.harmonic_n hn)).trans
        (mul_le_mul_of_nonneg_right (hDiv n le_rfl) (zero_le_one.trans hL)))
  unfold V at hG
  rw [sum_image hi] at hG
  calc
    _ ≤ ∑ i ∈ s, C * (((itemStep i).gcd n : ℝ) / itemStep i) := by
      refine sum_le_sum fun i hi => ?_
      refine (mul_le_mul_of_nonneg_left (Low.single_row hn (hs hi) keep hT0 hDiv)
        (Nat.cast_nonneg _)).trans_eq ?_
      rw [Nat.gcd_comm n]
      unfold C
      ring
    _ ≤ C * (T * logBudget n) := by rw [← mul_sum]; exact mul_le_mul_of_nonneg_left hG hC
    _ = _ := by unfold C; ring

def gcdCap (n : ℕ) : ℕ := ⌊modulusLoss n⌋₊

theorem large_gcd_mass {n : ℕ} (hn : 1 ≤ n) {s : Finset (ℕ × ℕ)}
    (hs : s ⊆ largeStepItems n) (hg : ∀ i ∈ s, gcdCap n < n.gcd (itemStep i))
    (keep : (ℕ × ℕ) → ℕ → ℕ → Prop) :
    (∑ i ∈ s, ‖longPrimeShiftReciprocalWindowRows n {i} keep 0 (n-1)‖) ≤
      2 * (n : ℝ) / logBudget n := by
  let T := divisorMaximum n
  let L := logBudget n
  have hT : 1 ≤ T := Low.max_one n
  have hL : 1 ≤ L := one_le_logBudget n
  have hT0 := zero_lt_one.trans_le hT
  have hL0 := zero_lt_one.trans_le hL
  apply (mul_le_mul_iff_right₀ (zero_lt_one.trans_le (Low.loss_one n))).mp
  rw [mul_sum]
  refine (sum_le_sum fun i hi => mul_le_mul_of_nonneg_right
    (show modulusLoss n ≤ (n.gcd (itemStep i) : ℝ) from
      ((Nat.floor_lt (zero_le_one.trans (Low.loss_one n))).mp (hg i hi)).le) (norm_nonneg _)).trans ?_
  refine (weighted_gcd_rows hn hs keep hT (Low.max_div n)).trans ?_
  calc
    _ ≤ 2 * (n : ℝ) * T^6 * L^6 := by gcongr <;> norm_num
    _ = T^6 * L^7 * (2 * (n : ℝ) / L) := by field_simp

end GoldbachB13Mid
end
#print axioms GoldbachB13Mid.Low.single_row
#print axioms GoldbachB13Mid.weighted_gcd_rows
#print axioms GoldbachB13Mid.large_gcd_mass
