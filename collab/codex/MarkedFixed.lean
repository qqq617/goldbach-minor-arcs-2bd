import MarkedEnergy

/-! Note 313. It suffices to bound the masses at a finite list of fixed cutoffs. -/
noncomputable section
open GoldbachB13Mid GoldbachCollab.Moments.A19 Finset Filter
open scoped Classical
namespace GoldbachCollab.MajorBridge


def gridOrder (A : ℕ) : ℕ := ⌈L A ^ 28⌉₊

def fixedTest : Prop :=
  ∀ᶠ A : ℕ in atTop, Even A → ∀ k ∈ endGrid A (gridOrder A),
    fixedMass A (shortMarkSet A) k * L A ^ 50 ≤ (A:ℝ)^2

theorem gridOrder_pos (A : ℕ) : 0 < gridOrder A :=
  Nat.ceil_pos.mpr (pow_pos (zero_lt_one.trans_le (one_L A)) _)

theorem endGrid_card_log {A : ℕ} (hA : 1 ≤ A) :
    ((endGrid A (gridOrder A)).card:ℝ) ≤ 12 * L A ^ 29 := by
  have hl := one_L A
  have hp := one_le_pow₀ hl (n := 28)
  have hj : (gridOrder A : ℝ) < L A ^ 28 + 1 :=
    Nat.ceil_lt_add_one (zero_le_one.trans hp)
  apply (Nat.cast_le.mpr (endGrid_card A (gridOrder A))).trans
  push_cast
  have hf : (Nat.log 2 A:ℝ) + 2 ≤ 4 * L A := by linarith [mark_log_card_bound hA]
  have hs : (gridOrder A:ℝ) + 1 ≤ 3 * L A ^ 28 := by linarith
  exact (mul_le_mul hf hs (by positivity) (by linarith)).trans_eq (by ring)

theorem fixed_grid_sum {A : ℕ} (hA : 1 ≤ A) (S : Finset ℕ)
    (h : ∀ k ∈ endGrid A (gridOrder A), fixedMass A S k * L A^50 ≤ (A:ℝ)^2) :
    (∑ k ∈ endGrid A (gridOrder A), fixedMass A S k) * L A ^ 21 ≤ 12 * (A:ℝ)^2 := by
  have hl := zero_lt_one.trans_le (one_L A)
  apply le_of_mul_le_mul_right _ (pow_pos hl 29)
  rw [mul_assoc,← pow_add, sum_mul]
  calc
    _ ≤ ∑ _k ∈ endGrid A (gridOrder A), (A:ℝ)^2 := sum_le_sum h
    _ ≤ _ := by
      rw [sum_const,nsmul_eq_mul]
      exact (mul_le_mul_of_nonneg_right (endGrid_card_log hA)
        (sq_nonneg _)).trans_eq (by ring)

theorem fixed_peak {A : ℕ} (hA : 1 ≤ A) (hL : 224 ≤ L A)
    (hmean : ∀ n : ℕ, n ≤ A → ‖meanRight A n‖ ≤ tau n * L A^3 * eta 2 A)
    {S : Finset ℕ} (hS : ∀ p ∈ S, p.Prime)
    (h : ∀ k ∈ endGrid A (gridOrder A), fixedMass A S k * L A^50 ≤ (A:ℝ)^2) :
    4 * L A ^ 20 * peakMass A S ≤ (A:ℝ)^2 := by
  have hl := zero_lt_one.trans_le (one_L A)
  have hj := gridOrder_pos A
  have hh : L A ^ 28 ≤ (gridOrder A:ℝ) := Nat.le_ceil _
  have hb : peakMass A S * L A ^ 21 ≤ 56 * (A:ℝ)^2 := by
    apply le_of_mul_le_mul_left _ (show 0 < (gridOrder A:ℝ) by positivity)
    rw [← mul_assoc]
    apply (mul_le_mul_of_nonneg_right (peak_grid hj S) (pow_pos hl 21).le).trans
    have h1 := mul_le_mul_of_nonneg_left (fixed_grid_sum hA S h)
      (by positivity : (0:ℝ) ≤ 2 * gridOrder A)
    have h2 := mul_le_mul_of_nonneg_left (sampleSquare_bound hA hmean hS)
      (by positivity : (0:ℝ) ≤ 4 * A * L A ^ 21)
    have h3 := mul_le_mul_of_nonneg_left hh (by positivity : (0:ℝ) ≤ 32 * (A:ℝ)^2)
    linarith only [h1,h2,h3]
  apply le_of_mul_le_mul_right _ hl
  linarith only [hb,mul_le_mul_of_nonneg_left hL (sq_nonneg (A:ℝ))]

theorem peak_of_fixed (h : fixedTest) : peakTest := by
  unfold peakTest
  filter_upwards [eventually_ge_atTop 1,L_atTop.eventually (eventually_ge_atTop 224),
    meanRight_bound 2,h] with A hA hL hm ht he
  exact fixed_peak (S := shortMarkSet A) hA hL hm (fun _ hp => (mem_filter.mp hp).2.1) (ht he)

theorem cofactor_of_fixed (h : fixedTest) : smallOnEven (centeredSum cofactorRow) :=
  cofactor_of_peak (peak_of_fixed h)

theorem two_bd_iff_prime_of_fixed (h : fixedTest) :
    receiptStatement ↔ smallOnEven (centeredSum primeRow) :=
  two_bd_iff_prime_of_peak (peak_of_fixed h)

theorem two_bd_of_fixed_long (hc : fixedTest) (hp : longTest) : receiptStatement :=
  two_bd_of_peak_long (peak_of_fixed hc) hp

end GoldbachCollab.MajorBridge
end
