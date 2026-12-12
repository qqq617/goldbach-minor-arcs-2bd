import BridgeMertens
import MertensTheorem

/-! Unconditional transfer between the two frozen statements. -/
open Finset MeasureTheory Filter
open scoped Classical
open GoldbachB13Mid GoldbachCollab.Moments.A19
open B13BilateralVaughanReductionProof
open DyadicMixedB4Scale DyadicMixedB4PairIntegral DyadicMixedB4EnergyTail
open DyadicMixedB4ArcCenters DyadicMixedB4Fourier DyadicMixedB4ArcDecomposition
open DyadicMixedB4YoungIntegral

noncomputable section
namespace GoldbachCollab.MajorBridge

theorem plain_mu_all (J : ℕ) : PlainEstimateAt J :=
  plain_of_mertens_at J (ordinary_mertens_all (J+1))

theorem harmonic_mu_all (J : ℕ) : HarmonicMuAt J :=
  harmonic_at_of_plain J (plain_mu_all _)

theorem moment_all (J : ℕ) :
    ∀ᶠ n : ℕ in atTop, secondMoment n * L n ^ J ≤ 4 * (n:ℝ)^2 :=
  moment_save J (harmonic_mu_all _)

theorem centre_all (J : ℕ) :
    ∀ᶠ n : ℕ in atTop, ‖H n * centre n‖ * L n ^ J ≤ 2 * n :=
  centre_save_at J (harmonic_mu_all _)

theorem harmonic_mu : HarmonicMu := harmonic_of_mertens ordinary_mertens

theorem centre_small_unconditional : smallOnEven (fun n => H n * centre n) :=
  centre_small harmonic_mu

/-- Complex norm control on every sufficiently large integer, with all sharp windows. -/
theorem pointwise_comparison :
    ∀ᶠ n : ℕ in atTop, ‖originalIntegral n - aggregate original n‖ ≤
      (n:ℝ)^(9/10:ℝ) + 2 * n / L n^2 :=
  comparison_of_mertens ordinary_mertens

/-- Neither direction requires GRH or an auxiliary arithmetic hypothesis. -/
theorem two_bd_iff_a19f : receiptStatement ↔ target :=
  frozen_iff_a19f_of_mertens ordinary_mertens

theorem receipt_of_a19f (h : target) : receiptStatement :=
  two_bd_iff_a19f.mpr h

theorem a19f_of_receipt (h : receiptStatement) : target :=
  two_bd_iff_a19f.mp h

theorem two_bd_iff_primeRow
    (hs : smallOnEven (aggregate small)) (hm : smallOnEven (aggregate middle)) :
    receiptStatement ↔ smallOnEven (aggregate primeRow) :=
  frozen_iff_primeRow_of_mertens ordinary_mertens hs hm

#print axioms pointwise_comparison
#print axioms two_bd_iff_a19f
#print axioms two_bd_iff_primeRow

end GoldbachCollab.MajorBridge
end
