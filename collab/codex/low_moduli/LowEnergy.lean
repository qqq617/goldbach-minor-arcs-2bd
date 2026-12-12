import LowCollision
import LowModes

/-! Summing the collisions over every reduced denominator. -/

noncomputable section
open Finset Conjectures.Goldbach.AnalyticLargeSieve_aux
open scoped Classical

namespace GoldbachB13Mid.Low

theorem gcd_mean {n V : ℕ} (hn : 1 ≤ n) {L : ℝ} (hL : 1 ≤ L)
    (hSum : (∑ r ∈ Icc 1 V, (r : ℝ)⁻¹) ≤ L) :
    (∑ q ∈ Icc 1 V, (q.gcd n : ℝ) / q) ≤ (n.divisors.card : ℝ) * L := by
  let F (d q : ℕ) := if d ∣ q then (d : ℝ) * (q : ℝ)⁻¹ else 0
  have hM (d : ℕ) (hd : d ∈ n.divisors) : (∑ q ∈ Icc 1 V, F d q) ≤ L := by
    have hdP := Nat.pos_of_mem_divisors hd
    have hdR : (0 : ℝ) < d := by exact_mod_cast hdP
    have h := sum_inv_trimmedDivisorModulus_le (j := 1) (by decide) hdP
      (Finset.Subset.refl (Icc 1 V)) hSum
    simp only [Nat.gcd_one_right, Nat.div_one, Nat.divisors_one, card_singleton,
      Nat.cast_one, one_mul] at h
    simp only [F]
    rw [← sum_filter, ← mul_sum]
    exact (mul_le_mul_of_nonneg_left h hdR.le).trans_eq (by field_simp)
  calc
    _ ≤ ∑ q ∈ Icc 1 V, ∑ d ∈ n.divisors, F d q := by
      refine sum_le_sum fun q _ => ?_
      have hm : q.gcd n ∈ n.divisors := Nat.mem_divisors.mpr ⟨Nat.gcd_dvd_right .., by omega⟩
      have h := single_le_sum (f := fun d => F d q)
        (fun d _ => by unfold F; split <;> positivity) hm
      simpa only [F, ite_eq_left (Nat.gcd_dvd_left q n), div_eq_mul_inv] using h
    _ ≤ _ := by
      rw [sum_comm]
      exact (sum_le_sum hM).trans_eq (by rw [sum_const, nsmul_eq_mul])

def column (n q j : ℕ) (s : Finset Item) : Finset Item :=
  s.filter (active n j q)

def coeff (n : ℕ) (s : Finset Item) (J : ℕ) (β : ℕ → Item → ℂ) (t : Mode) : ℂ :=
  ∑ j ∈ Icc 1 J, ∑ i ∈ s, β j i * piece n j i t

theorem column_norm {n j q V : ℕ} (hn : 1 ≤ n) (hj : 1 ≤ j) (hq : 1 ≤ q)
    {s : Finset Item} (hs : s ⊆ largeStepItems n) (hV : ∀ i ∈ s, itemStep i ≤ V)
    {L A T : ℝ} (hSum : (∑ r ∈ Icc 1 V, (r : ℝ)⁻¹) ≤ L)
    (hT : (j.divisors.card : ℝ) ≤ T) (hA : 0 ≤ A)
    (β : ℕ → Item → ℂ) (hβ : ∀ i ∈ s, ‖β j i‖ ≤ A) :
    (∑ i ∈ column n q j s, ‖β j i * (modulus j i : ℂ)⁻¹‖) ≤
      A * T * L * (q : ℝ)⁻¹ := by
  let S := column n q j s
  let Vals := S.image itemStep
  have hV' : Vals ⊆ Icc 1 V := by
    intro v hv
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hv
    have hi' := (mem_filter.mp hi).1
    exact mem_Icc.mpr ⟨largeStepItem_positive (hs hi'), hV i hi'⟩
  have hf : Vals.filter (fun v => q ∣ v / v.gcd j) = Vals := by
    refine filter_true_of_mem fun v hv => ?_
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hv
    exact (mem_filter.mp hi).2.2.2.1
  have hInj : Set.InjOn itemStep (S : Set Item) := by
    intro i hi k hk he
    exact itemStep_injective_on_largeStepItems hn (hs (mem_filter.mp hi).1)
      (hs (mem_filter.mp hk).1) he
  have h := sum_inv_trimmedDivisorModulus_le hj hq hV' hSum
  rw [hf, show Vals = S.image itemStep from rfl, sum_image hInj] at h
  have hL : 0 ≤ L := (sum_nonneg fun _ _ => by positivity).trans hSum
  calc
    _ ≤ ∑ i ∈ S, A * (modulus j i : ℝ)⁻¹ := by
      refine sum_le_sum fun i hi => ?_
      rw [norm_mul, norm_inv, Complex.norm_natCast]
      exact mul_le_mul_of_nonneg_right (hβ i (mem_filter.mp hi).1) (by positivity)
    _ ≤ A * (((j.divisors.card : ℝ) * L) * (q : ℝ)⁻¹) := by
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left h hA
    _ ≤ A * ((T * L) * (q : ℝ)⁻¹) := by gcongr
    _ = _ := by ring

theorem coeff_energy_q {n J V q : ℕ} (hn : 1 ≤ n) (hq : 1 ≤ q)
    {s : Finset Item} (hs : s ⊆ largeStepItems n) (hV : ∀ i ∈ s, itemStep i ≤ V)
    {L A T : ℝ} (hSum : (∑ r ∈ Icc 1 V, (r : ℝ)⁻¹) ≤ L)
    (hT : ∀ j ∈ Icc 1 J, (j.divisors.card : ℝ) ≤ T) (hA : 0 ≤ A)
    (β : ℕ → Item → ℂ) (hβ : ∀ j ∈ Icc 1 J, ∀ i ∈ s, ‖β j i‖ ≤ A) :
    (∑ a ∈ numerators q, (q : ℝ) * ‖coeff n s J β ⟨q,a⟩‖^2) ≤
      ((J : ℝ) * ((q.gcd n : ℝ) / q) + 1) * (J * (A * T * L)^2) := by
  let : NeZero q := ⟨Nat.ne_of_gt hq⟩
  let S (j : ℕ) := column n q j s
  let c (j : ℕ) (i : Item) := β j i * (modulus j i : ℂ)⁻¹
  have he (a : ℕ) :
      coeff n s J β ⟨q,a⟩ = ∑ j ∈ Icc 1 J, ∑ i ∈ S j,
        c j i * Ex (-(rep n j i : ℝ) * ((a : ℝ)/q)) := by
    refine sum_congr rfl fun j _ => ?_
    unfold S column
    rw [sum_filter]
    refine sum_congr rfl fun i _ => ?_
    by_cases h : active n j q i <;> simp [piece, h, c, mul_assoc]
  have h := collision_energy (q := q) (n := n) (J := J) S (rep n) c
    (fun _ _ _ hi => active_modEq (mem_filter.mp hi).2)
    (fun j hj => column_norm hn (mem_Icc.mp hj).1 hq hs hV hSum (hT j hj) hA β (hβ j hj))
  simp_rw [he]
  rw [← mul_sum]
  have hqr : (0 : ℝ) < q := by exact_mod_cast hq
  refine (mul_le_mul_of_nonneg_left h hqr.le).trans_eq ?_
  field_simp

/-- The column estimate can use all genuine moduli. Only the frequency
sieve and its collision count depend on the smaller denominator cap. -/
theorem step_le_n {n : ℕ} (hn : 1 ≤ n) {i : Item} (hi : i ∈ largeStepItems n) :
    itemStep i ≤ n := by
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have hb : (i.1 : ℝ) ≤ (n : ℝ)^(1/2 : ℝ) := low_le_pow (largeStepItem_data hi).1.2.1
  have hd : (i.2 : ℝ) ≤ (n : ℝ)^(1/16 : ℝ) := low_le_pow (largeStepItem_data hi).2.2
  have h := mul_le_mul hd hb (Nat.cast_nonneg _) (by positivity)
  rw [← Real.rpow_add (zero_lt_one.trans_le hnR)] at h
  unfold itemStep
  exact_mod_cast h.trans (Real.rpow_le_self_of_one_le hnR (by norm_num))

theorem harmonic_n {n : ℕ} (hn : 1 ≤ n) :
    (∑ r ∈ Icc 1 n, (r : ℝ)⁻¹) ≤ B13BilateralVaughanReductionProof.DyadicMixedB4EnergyTail.logBudget n := by
  have hnR : (0 : ℝ) < n := by exact_mod_cast (show 0 < n by omega)
  exact (sum_inv_Icc_le n).trans (add_le_add le_rfl (Real.log_le_log hnR (by linarith)))

theorem harmonic_sub {n V : ℕ} (hVn : V ≤ n) {L : ℝ}
    (hN : (∑ r ∈ Icc 1 n, (r : ℝ)⁻¹) ≤ L) :
    (∑ r ∈ Icc 1 V, (r : ℝ)⁻¹) ≤ L :=
  (sum_le_sum_of_subset_of_nonneg (Icc_subset_Icc_right hVn) fun _ _ _ => by positivity).trans hN

theorem coeff_energy {n J V : ℕ} (hn : 1 ≤ n) (hJ : J ≤ V)
    {s : Finset Item} (hs : s ⊆ largeStepItems n) (hVn : V ≤ n)
    {L A T : ℝ} (hL : 1 ≤ L) (hN : (∑ r ∈ Icc 1 n, (r : ℝ)⁻¹) ≤ L)
    (hT : 1 ≤ T) (hnT : (n.divisors.card : ℝ) ≤ T)
    (hjT : ∀ j ∈ Icc 1 J, (j.divisors.card : ℝ) ≤ T) (hA : 0 ≤ A)
    (β : ℕ → Item → ℂ) (hβ : ∀ j ∈ Icc 1 J, ∀ i ∈ s, ‖β j i‖ ≤ A) :
    (∑ t ∈ reducedFractionModes V, (t.1 : ℝ) * ‖coeff n s J β t‖^2) ≤
      2 * J * V * A^2 * T^3 * L^3 := by
  have hSum := harmonic_sub hVn hN
  have hL0 := zero_le_one.trans hL
  have hT0 := zero_le_one.trans hT
  have hG : (∑ q ∈ Icc 1 V, (q.gcd n : ℝ) / q) ≤ T * L :=
    (gcd_mean hn hL hSum).trans (mul_le_mul_of_nonneg_right hnT hL0)
  have hFac : (∑ q ∈ Icc 1 V, ((J : ℝ) * ((q.gcd n : ℝ) / q) + 1)) ≤ 2 * V * T * L := by
    rw [sum_add_distrib, ← mul_sum, sum_const, nsmul_eq_mul, mul_one, Nat.card_Icc, Nat.add_sub_cancel]
    have hR : (J : ℝ) ≤ V := by exact_mod_cast hJ
    have h₁ := mul_le_mul hR hG (sum_nonneg fun _ _ => by positivity) (Nat.cast_nonneg _)
    have h₂ := mul_le_mul_of_nonneg_left (one_le_mul_of_one_le_of_one_le hT hL) (Nat.cast_nonneg V : (0:ℝ) ≤ V)
    linarith only [h₁, h₂]
  unfold reducedFractionModes
  rw [sum_sigma]
  refine (sum_le_sum fun q hq => coeff_energy_q hn (mem_Icc.mp hq).1 hs
    (fun _ hi => step_le_n hn (hs hi)) hN hjT hA β hβ).trans ?_
  rw [← sum_mul]
  exact (mul_le_mul_of_nonneg_right hFac (by positivity : 0 ≤ (J : ℝ) * (A*T*L)^2)).trans_eq
    (by ring)

theorem wave_sieve {n J V B R : ℕ} (hn : 1 ≤ n) (hJ : J ≤ V)
    (hB : 0 < B) (hv : 0 < V) (hR : R ≤ B*V)
    {s : Finset Item} (hs : s ⊆ largeStepItems n) (hVn : V ≤ n)
    (hb : ∀ i ∈ s, B ≤ i.1)
    {L A T : ℝ} (hL : 1 ≤ L) (hN : (∑ r ∈ Icc 1 n, (r : ℝ)⁻¹) ≤ L)
    (hT : 1 ≤ T) (hnT : (n.divisors.card : ℝ) ≤ T)
    (hjT : ∀ j ∈ Icc 1 J, (j.divisors.card : ℝ) ≤ T) (hA : 0 ≤ A)
    (β : ℕ → Item → ℂ) (hβ : ∀ j ∈ Icc 1 J, ∀ i ∈ s, ‖β j i‖ ≤ A) (z : ℕ → ℂ) :
    ‖∑ w ∈ Ico 1 (1+R), z w * ∑ j ∈ Icc 1 J, ∑ i ∈ s, β j i * wave n V j i w‖^2 ≤
      20 * J * (V : ℝ)^2 * A^2 * T^3 * L^4 * ∑ w ∈ Ico 1 (1+R), ‖z w‖^2 := by
  have hSupp (t : Mode) (ht : t ∈ reducedFractionModes V) (hlt : t.1 < B) :
      coeff n s J β t = 0 := by
    have ht0 := (mem_Icc.mp (mem_sigma.mp ht).1).1
    refine sum_eq_zero fun j _ => sum_eq_zero fun i hi => ?_
    have hNo : ¬active n j t.1 i := fun h =>
      hlt.not_ge ((hb i hi).trans (Nat.le_of_dvd ht0 h.2.2.2))
    simp [piece, hNo]
  have hWave (w : ℕ) : (∑ j ∈ Icc 1 J, ∑ i ∈ s, β j i * wave n V j i w) =
      ∑ t ∈ reducedFractionModes V, coeff n s J β t * reducedFractionExponential t w := by
    simp only [coeff, wave, mul_sum, sum_mul, mul_assoc]
    conv_rhs => rw [sum_comm]
    exact sum_congr rfl fun _ _ => sum_comm
  simp_rw [hWave]
  refine (weighted_sieve 1 hB hv hR hL (harmonic_sub hVn hN) z (coeff n s J β) hSupp).trans ?_
  have hC := coeff_energy hn hJ hs hVn hL hN hT hnT hjT hA β hβ
  have hL0 := zero_le_one.trans hL
  have hZ : 0 ≤ ∑ w ∈ Ico 1 (1+R), ‖z w‖^2 := sum_nonneg fun _ _ => sq_nonneg _
  exact (mul_le_mul_of_nonneg_right hC
    (by positivity : 0 ≤ 10 * (V : ℝ) * L * ∑ w ∈ Ico 1 (1+R), ‖z w‖^2)).trans_eq (by ring)

end GoldbachB13Mid.Low
end

#print axioms GoldbachB13Mid.Low.coeff_energy
#print axioms GoldbachB13Mid.Low.wave_sieve
