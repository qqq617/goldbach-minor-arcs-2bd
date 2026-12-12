import MuHarmonic
import MuMertens

/-! Conditional comparison, instantiated by ordinary_mertens in BridgeFinal. -/
open Finset MeasureTheory Filter
open scoped Classical
open GoldbachB13Mid GoldbachCollab.Moments.A19
open B13BilateralVaughanReductionProof
open DyadicMixedB4Scale DyadicMixedB4PairIntegral DyadicMixedB4EnergyTail
open DyadicMixedB4ArcCenters DyadicMixedB4Fourier DyadicMixedB4ArcDecomposition
open DyadicMixedB4YoungIntegral

noncomputable section
namespace GoldbachCollab.MajorBridge

theorem harmonic_of_mertens (h : MertensBound) : HarmonicMu :=
  harmonic_of_plain (plain_of_mertens h)

theorem comparison_of_mertens (h : MertensBound) :
    ∀ᶠ n : ℕ in atTop, ‖originalIntegral n - aggregate original n‖ ≤
      (n:ℝ)^(9/10:ℝ) + 2 * n / L n^2 := by
  filter_upwards [minor_error,centre_save (harmonic_of_mertens h)] with n he hc
  have hl := zero_lt_one.trans_le (one_L n)
  have hi : originalIntegral n - aggregate original n =
      (originalIntegral n - centred n) - H n * centre n := by unfold centred; ring
  rw [hi]
  exact (norm_sub_le ..).trans (add_le_add he ((le_div_iff₀ (by positivity)).mpr hc))

theorem frozen_iff_a19f_of_mertens (h : MertensBound) :
    receiptStatement ↔ target := frozen_iff_a19f_of_plain (plain_of_mertens h)

theorem frozen_iff_primeRow_of_mertens (h : MertensBound)
    (hs : smallOnEven (aggregate small)) (hm : smallOnEven (aggregate middle)) :
    receiptStatement ↔ smallOnEven (aggregate primeRow) :=
  frozen_iff_primeRow_of_harmonic (harmonic_of_mertens h) hs hm

#print axioms comparison_of_mertens
#print axioms frozen_iff_a19f_of_mertens
#print axioms frozen_iff_primeRow_of_mertens

end GoldbachCollab.MajorBridge
end
