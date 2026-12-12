import LowUniform

/-! No cancellation between distinct outer rows is needed. -/

noncomputable section
open Finset Filter
open B13BilateralVaughanReductionProof DyadicMixedB4EnergyTail
open scoped Classical
namespace GoldbachB13Mid
namespace Low

theorem real_l1 {ι : Type*} {s : Finset ι} {x : ι → ℝ} {B : ℝ}
    (h : ∀ t ⊆ s, |∑ i ∈ t, x i| ≤ B) :
    ∑ i ∈ s, |x i| ≤ 2 * B := by
  have hp := (abs_le.mp (h (s.filter fun i => 0 ≤ x i) (filter_subset ..))).2
  have hm := (abs_le.mp (h (s.filter fun i => ¬0 ≤ x i) (filter_subset ..))).1
  have hEq : ∑ i ∈ s, |x i| =
      (∑ i ∈ s with 0 ≤ x i, x i) - ∑ i ∈ s with ¬0 ≤ x i, x i := by
    rw [sum_filter, sum_filter, ← sum_sub_distrib]
    refine sum_congr rfl fun i _ => ?_
    by_cases hi : 0 ≤ x i
    · simp [hi, abs_of_nonneg hi]
    · simp [hi, abs_of_neg (lt_of_not_ge hi)]
  rw [hEq]
  linarith

theorem complex_l1 {ι : Type*} {s : Finset ι} {z : ι → ℂ} {B : ℝ}
    (h : ∀ t ⊆ s, ‖∑ i ∈ t, z i‖ ≤ B) :
    ∑ i ∈ s, ‖z i‖ ≤ 4 * B := by
  have hRe (t : Finset ι) (ht : t ⊆ s) : |∑ i ∈ t, (z i).re| ≤ B := by
    simpa only [Complex.re_sum] using (Complex.abs_re_le_norm _).trans (h t ht)
  have hIm (t : Finset ι) (ht : t ⊆ s) : |∑ i ∈ t, (z i).im| ≤ B := by
    simpa only [Complex.im_sum] using (Complex.abs_im_le_norm _).trans (h t ht)
  refine (sum_le_sum fun i _ => Complex.norm_le_abs_re_add_abs_im (z i)).trans ?_
  rw [sum_add_distrib]
  exact (add_le_add (real_l1 hRe) (real_l1 hIm)).trans_eq (by ring)

end Low

theorem remainingOn_singletons (n : ℕ) (s : Finset (ℕ × ℕ)) :
    ∑ i ∈ s, remainingOn n {i} = remainingOn n s := by
  simp only [remainingOn, longPrimeShiftReciprocalWindowRows, sum_singleton]

/-- Each item is an entire inner convolution, with the original reciprocal kernel. -/
theorem sum_norm_remainingOn_le {n V : ℕ} (hn : 2 ≤ n)
    (hScale : (2 : ℝ) ≤ (n : ℝ)^(1/1024 : ℝ))
    (hMin : longPrimeShiftRemoteModulusCap n ≤ V) (hMax : V ≤ floorPow n (1/2 : ℝ))
    {T : ℝ} (hT : 1 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T)
    {s : Finset (ℕ × ℕ)} (hs : s ⊆ longPrimeShiftWideItems n)
    (hv : ∀ i ∈ s, itemStep i ≤ V) :
    (∑ i ∈ s, ‖remainingOn n {i}‖) ≤ 4 * (10 * (n : ℝ)^(209/256 : ℝ) * T^5 * (logBudget n)^3 +
      174 * (Real.sqrt n * V) * T^6 * (logBudget n)^6) := by
  apply Low.complex_l1
  intro t ht
  rw [remainingOn_singletons]
  exact remainingOn_wide_le hn hScale hMin hMax hT hDiv (ht.trans hs) fun i hi => hv i (ht hi)

end GoldbachB13Mid
end
#print axioms GoldbachB13Mid.sum_norm_remainingOn_le
