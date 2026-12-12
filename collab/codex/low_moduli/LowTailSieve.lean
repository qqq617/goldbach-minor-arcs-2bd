import LowEnergy
import LowInterval

/-! The complementary sieve when the column length is below every marked prime. -/

noncomputable section
open Finset
open scoped Classical
namespace GoldbachB13Mid.Low

theorem coeff_support {n J B : ℕ} {s : Finset Item} (hb : ∀ i ∈ s, B ≤ i.1)
    (β : ℕ → Item → ℂ) (t : Mode) (ht : 1 ≤ t.1) (hlt : t.1 < B) :
    coeff n s J β t = 0 := by
  refine sum_eq_zero fun j _ => sum_eq_zero fun i hi => ?_
  have hNo : ¬active n j t.1 i := fun h =>
    hlt.not_ge ((hb i hi).trans (Nat.le_of_dvd ht h.2.2.2))
  simp [piece, hNo]

theorem unweighted_energy {n J V B : ℕ} (hn : 1 ≤ n) (hJ : J ≤ B)
    {s : Finset Item} (hs : s ⊆ largeStepItems n) (hVn : V ≤ n)
    (hb : ∀ i ∈ s, B ≤ i.1)
    {L A T : ℝ} (hL : 1 ≤ L) (hN : (∑ r ∈ Icc 1 n, (r : ℝ)⁻¹) ≤ L)
    (hT : 1 ≤ T) (hnT : (n.divisors.card : ℝ) ≤ T)
    (hjT : ∀ j ∈ Icc 1 J, (j.divisors.card : ℝ) ≤ T) (hA : 0 ≤ A)
    (β : ℕ → Item → ℂ) (hβ : ∀ j ∈ Icc 1 J, ∀ i ∈ s, ‖β j i‖ ≤ A) :
    (∑ t ∈ reducedFractionModes V, ‖coeff n s J β t‖^2) ≤ 2 * J * A^2 * T^3 * L^3 := by
  have hSum := harmonic_sub hVn hN
  have hL0 := zero_le_one.trans hL
  have hT0 := zero_le_one.trans hT
  let E := (J : ℝ) * (A*T*L)^2
  have hE : 0 ≤ E := by unfold E; positivity
  have hG : (∑ q ∈ Icc 1 V, (q.gcd n : ℝ) / q) ≤ T * L :=
    (gcd_mean hn hL hSum).trans (mul_le_mul_of_nonneg_right hnT hL0)
  have hFac : (∑ q ∈ Icc 1 V, ((q.gcd n : ℝ) / q + (q : ℝ)⁻¹)) ≤ 2 * T * L := by
    rw [sum_add_distrib]
    linarith only [hG, hSum, mul_le_mul_of_nonneg_right hT hL0]
  have hEach (q : ℕ) (hq : q ∈ Icc 1 V) : (∑ a ∈ numerators q, ‖coeff n s J β ⟨q,a⟩‖^2) ≤
      ((q.gcd n : ℝ) / q + (q : ℝ)⁻¹) * E := by
    have hq0 := (mem_Icc.mp hq).1
    have hqr : (0 : ℝ) < q := by exact_mod_cast hq0
    by_cases h : B ≤ q
    · have hjq : (J : ℝ) ≤ q := by exact_mod_cast hJ.trans h
      have ht := coeff_energy_q hn hq0 hs (fun _ hi => step_le_n hn (hs hi)) hN hjT hA β hβ
      rw [← mul_sum] at ht
      apply (mul_le_mul_iff_right₀ hqr).mp
      refine ht.trans ?_
      have hX : (J : ℝ) * ((q.gcd n : ℝ)/q) + 1 ≤
          q * ((q.gcd n : ℝ)/q + (q : ℝ)⁻¹) := by
        rw [mul_add, mul_inv_cancel₀ hqr.ne']
        exact add_le_add (mul_le_mul_of_nonneg_right hjq (by positivity)) le_rfl
      rw [← mul_assoc (q : ℝ)]
      exact mul_le_mul_of_nonneg_right hX hE
    · have h0 (a : ℕ) : coeff n s J β ⟨q,a⟩ = 0 := coeff_support hb β _ hq0 (lt_of_not_ge h)
      simp only [h0, norm_zero, zero_pow (by decide : 2 ≠ 0), sum_const_zero]
      positivity
  unfold reducedFractionModes
  rw [sum_sigma]
  refine (sum_le_sum hEach).trans ?_
  rw [← sum_mul]
  exact (mul_le_mul_of_nonneg_right hFac hE).trans_eq (by unfold E; ring)

theorem short_column_sieve {n J V B R : ℕ} (hn : 1 ≤ n) (hJ : J ≤ B)
    (hR : (R : ℝ) ≤ (V : ℝ)^2)
    {s : Finset Item} (hs : s ⊆ largeStepItems n) (hVn : V ≤ n)
    (hb : ∀ i ∈ s, B ≤ i.1)
    {L A T : ℝ} (hL : 1 ≤ L) (hN : (∑ r ∈ Icc 1 n, (r : ℝ)⁻¹) ≤ L)
    (hT : 1 ≤ T) (hnT : (n.divisors.card : ℝ) ≤ T)
    (hjT : ∀ j ∈ Icc 1 J, (j.divisors.card : ℝ) ≤ T) (hA : 0 ≤ A)
    (β : ℕ → Item → ℂ) (hβ : ∀ j ∈ Icc 1 J, ∀ i ∈ s, ‖β j i‖ ≤ A) (z : ℕ → ℂ) :
    ‖∑ w ∈ Ico 1 (1+R), z w * ∑ j ∈ Icc 1 J, ∑ i ∈ s, β j i * wave n V j i w‖^2 ≤
      10 * J * (V : ℝ)^2 * A^2 * T^3 * L^3 * ∑ w ∈ Ico 1 (1+R), ‖z w‖^2 := by
  have hWave (w : ℕ) : (∑ j ∈ Icc 1 J, ∑ i ∈ s, β j i * wave n V j i w) =
      ∑ t ∈ reducedFractionModes V, coeff n s J β t * reducedFractionExponential t w := by
    simp only [coeff, wave, mul_sum, sum_mul, mul_assoc]
    conv_rhs => rw [sum_comm]
    exact sum_congr rfl fun _ _ => sum_comm
  simp_rw [hWave]
  refine (norm_weighted_reducedFractionExpansion_sq_le 1 R V z (coeff n s J β)).trans ?_
  have hC := unweighted_energy hn hJ hs hVn hb hL hN hT hnT hjT hA β hβ
  have hL0 := zero_le_one.trans hL
  have hT0 := zero_le_one.trans hT
  have hZ : 0 ≤ ∑ w ∈ Ico 1 (1+R), ‖z w‖^2 := sum_nonneg fun _ _ => sq_nonneg _
  have hR' : Real.pi * (R : ℝ) + (V : ℝ)^2 ≤ 5 * (V : ℝ)^2 := by
    linarith only [mul_le_mul Real.pi_le_four hR (Nat.cast_nonneg _) (by norm_num)]
  exact (mul_le_mul hC (mul_le_mul_of_nonneg_right hR' hZ)
    (by positivity) (by positivity)).trans_eq (by ring)

end GoldbachB13Mid.Low
end
#print axioms GoldbachB13Mid.Low.short_column_sieve
