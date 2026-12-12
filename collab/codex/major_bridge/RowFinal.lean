import BridgeFinal
import RowCorrelation

/-! Uniform transfer for individual right-prime restrictions and bounded multipliers. -/
open Finset MeasureTheory Filter
open scoped Classical
open GoldbachB13Mid GoldbachCollab.Moments.A19
open B13BilateralVaughanReductionProof
open DyadicMixedB4Scale DyadicMixedB4PairIntegral DyadicMixedB4EnergyTail
open DyadicMixedB4ArcCenters DyadicMixedB4Fourier DyadicMixedB4ArcDecomposition
open DyadicMixedB4YoungIntegral

noncomputable section
namespace GoldbachCollab.MajorBridge


def comparisonBound (n : ℕ) := (n:ℝ)^(9/10:ℝ) + 2 * n / L n^2

theorem absolute_rows_split :
    ∀ᶠ n : ℕ in atTop, (∑ b ∈ middlePrimes n, ‖rowMinor n b - rowTotal n b‖) ≤
      (n:ℝ)^(9/10:ℝ) + ‖H n * centre n‖ := by
  filter_upwards [absolute_centred_rows] with n hr
  calc
    _ ≤ ∑ b ∈ middlePrimes n, (‖rowTotal n b - rowMinor n b - rowCentre n b‖ + ‖rowCentre n b‖) := by
      refine sum_le_sum fun b _ => ?_
      rw [norm_sub_rev]
      exact (le_of_eq (congrArg norm (sub_add_cancel (rowTotal n b - rowMinor n b)
        (rowCentre n b)).symm)).trans (norm_add_le ..)
    _ ≤ _ := by
      rw [sum_add_distrib,rowCentre_sum]
      exact add_le_add hr le_rfl

/-- The absolute differences may be summed over all prime rows. -/
theorem absolute_rows :
    ∀ᶠ n : ℕ in atTop, (∑ b ∈ middlePrimes n, ‖rowMinor n b - rowTotal n b‖) ≤
      comparisonBound n := by
  filter_upwards [absolute_rows_split,centre_save harmonic_mu] with n hr hc
  have hl := zero_lt_one.trans_le (one_L n)
  exact hr.trans (add_le_add le_rfl ((le_div_iff₀ (by positivity)).mpr hc))

theorem row_weight_bound (n : ℕ) (w : ℕ → ℂ) (hw : ∀ b ∈ middlePrimes n, ‖w b‖ ≤ 1) :
    ‖(∑ b ∈ middlePrimes n, w b * rowMinor n b) - (∑ b ∈ middlePrimes n, w b * rowTotal n b)‖ ≤
      ∑ b ∈ middlePrimes n, ‖rowMinor n b - rowTotal n b‖ := by
  rw [← sum_sub_distrib]
  apply (norm_sum_le ..).trans
  refine sum_le_sum fun b hb => ?_
  rw [← mul_sub,norm_mul]
  exact mul_le_of_le_one_left (norm_nonneg _) (hw b hb)

theorem weighted_rows :
    ∀ᶠ n : ℕ in atTop, ∀ w : ℕ → ℂ, (∀ b ∈ middlePrimes n, ‖w b‖ ≤ 1) →
      ‖(∑ b ∈ middlePrimes n, w b * rowMinor n b) -
        (∑ b ∈ middlePrimes n, w b * rowTotal n b)‖ ≤ comparisonBound n := by
  filter_upwards [absolute_rows] with n h w hw
  exact (row_weight_bound n w hw).trans h

theorem comparisonBound_small {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ n : ℕ in atTop, comparisonBound n ≤ ε * n := by
  have hp := eventually_power_log_budget_at_exponent (p:=9/10) (a:=0) (b:=0) (t:=1/2)
    (by norm_num) (by norm_num) (D:=1) le_rfl (K:=1) (by norm_num) (half_pos hε)
  have hlim : Tendsto (fun n : ℕ => Real.log (n:ℝ)) atTop atTop :=
    Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  filter_upwards [eventually_ge_atTop 1,hp,hlim.eventually (eventually_ge_atTop (4/ε))]
    with n hn hx hl
  have hb : (n:ℝ)^(9/10:ℝ) ≤ ε/2 * n := by simpa using hx
  have h0 := one_L n
  have h1 := zero_lt_one.trans_le h0
  have h2 : 4 ≤ L n^2 * ε := by
    apply (div_le_iff₀ hε).mp
    have hs : Real.log (n:ℝ) ≤ L n := DyadicMixedB4TailScale.log_le_logBudget hn le_rfl
    exact hl.trans (hs.trans (by nlinarith))
  have hg : 2 * n / L n^2 ≤ ε/2 * n := by
    apply (div_le_iff₀ (by positivity)).mpr
    linarith only [mul_le_mul_of_nonneg_right h2 (Nat.cast_nonneg n)]
  unfold comparisonBound
  linarith only [hb,hg]

/-- The threshold is uniform even over N-dependent choices of signs or subsets. -/
theorem uniform_rows :
    ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n ≥ N, ∀ w : ℕ → ℂ, (∀ b ∈ middlePrimes n, ‖w b‖ ≤ 1) →
      ‖(∑ b ∈ middlePrimes n, w b * rowMinor n b) -
        (∑ b ∈ middlePrimes n, w b * rowTotal n b)‖ ≤ ε * n := by
  intro ε hε
  obtain ⟨N,hN⟩ := eventually_atTop.mp (weighted_rows.and (comparisonBound_small hε))
  exact ⟨N,fun n hn w hw => ((hN n hn).1 w hw).trans (hN n hn).2⟩

theorem rows_subset :
    ∀ᶠ n : ℕ in atTop, ∀ S ⊆ middlePrimes n,
      ‖(∑ b ∈ S, rowMinor n b) - (∑ b ∈ S, rowTotal n b)‖ ≤ comparisonBound n := by
  filter_upwards [absolute_rows] with n h S hs
  rw [← sum_sub_distrib]
  exact (norm_sum_le ..).trans ((sum_le_sum_of_subset_of_nonneg hs
    (fun _ _ _ => norm_nonneg _)).trans h)

theorem weighted_rows_iff (w : ℕ → ℕ → ℂ)
    (hw : ∀ n : ℕ, ∀ b ∈ middlePrimes n, ‖w n b‖ ≤ 1) :
    smallOnEven (fun n => ∑ b ∈ middlePrimes n, w n b * rowMinor n b) ↔
    smallOnEven (fun n => ∑ b ∈ middlePrimes n, w n b * rowTotal n b) := by
  have h : smallOnEven (fun n => (∑ b ∈ middlePrimes n, w n b * rowMinor n b) -
      (∑ b ∈ middlePrimes n, w n b * rowTotal n b)) := by
    intro ε hε
    obtain ⟨N,hN⟩ := uniform_rows ε hε
    exact ⟨N,fun n hn _ => (Complex.abs_re_le_norm _).trans (hN n hn _ (hw n))⟩
  constructor
  · intro hx
    simpa only [sub_sub_cancel] using small_sub hx h
  · intro hx
    simpa only [sub_add_cancel] using small_add h hx

#print axioms absolute_rows
#print axioms weighted_rows
#print axioms uniform_rows
#print axioms rows_subset
#print axioms weighted_rows_iff

end GoldbachCollab.MajorBridge
end
