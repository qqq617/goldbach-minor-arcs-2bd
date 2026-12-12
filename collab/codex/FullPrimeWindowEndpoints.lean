import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace GoldbachCollab.FullPrimeWindowEndpoints

/-- Testing two divisors of v leaves the entire factor a in the modulus. -/
theorem scaledLcm (a d h v : ℕ) (ha : 0 < a) :
    a * Nat.lcm d h ∣ a * v ↔ d ∣ v ∧ h ∣ v := by
  rw [Nat.mul_dvd_mul_iff_left ha]
  exact ⟨fun hv => ⟨(Nat.dvd_lcm_left d h).trans hv, (Nat.dvd_lcm_right d h).trans hv⟩,
    fun ⟨hd, hh⟩ => Nat.lcm_dvd hd hh⟩

theorem freeProductRange {β γ : ℚ} (hb : 479/1000 ≤ β) (hb' : β ≤ 481/1000)
    (he : 59/1000 ≤ γ) (he' : γ ≤ 61/1000) :
    269/500 ≤ β+γ ∧ β+γ ≤ 271/500 ∧ 229/500 ≤ 1-β-γ ∧ 1-β-γ ≤ 231/500 := by
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

theorem arcAndExceptionExponents :
    (271/500 : ℚ) + 229/500 = 1 ∧
    2*(271/500 : ℚ) + 2*(229/500)-1 = 1 ∧
    1 + 2*(271/500 : ℚ) - 2 = 21/250 := by norm_num

theorem compositeWindow {α β η : ℚ} (ha : 199/1000 ≤ α) (ha' : α ≤ 201/1000)
    (hb : 479/1000 ≤ β) (hb' : β ≤ 481/1000) (hn : 0 ≤ η) (hn' : η ≤ 1/1000) :
    317/1000 ≤ 1-η-α-β ∧ 2*(1-η-α-β) < 63/64-α := by constructor <;> linarith

theorem cancelledCofactor {p w D : ℚ} (hp : 0 < p) (hD : 0 ≤ D)
    (hv : D*D < p*w) (h : p*w ≤ p*D) : w ≤ D ∧ D < p := by
  constructor
  · exact (mul_le_mul_iff_right₀ hp).mp h
  · by_contra! hle
    exact (not_lt_of_ge (h.trans (mul_le_mul_of_nonneg_right hle hD))) hv

theorem frequencyMargin {η : ℚ} (hη : 0 < η) :
    -η+3*(η/20) < -η/2 := by linarith

theorem inverseSumMargins {h q b : ℚ} (hh : h ≤ 62/1000)
    (hlo : 45/100 ≤ q) (hhi : q ≤ 522/1000) (hb : 478/1000 ≤ b) :
    2*h+q/2-b < -(9/100) ∧ 2*h-q/2 < -(9/100) := by constructor <;> linarith

end GoldbachCollab.FullPrimeWindowEndpoints

#print axioms GoldbachCollab.FullPrimeWindowEndpoints.scaledLcm
#print axioms GoldbachCollab.FullPrimeWindowEndpoints.freeProductRange
#print axioms GoldbachCollab.FullPrimeWindowEndpoints.arcAndExceptionExponents
#print axioms GoldbachCollab.FullPrimeWindowEndpoints.compositeWindow
#print axioms GoldbachCollab.FullPrimeWindowEndpoints.cancelledCofactor
#print axioms GoldbachCollab.FullPrimeWindowEndpoints.frequencyMargin
#print axioms GoldbachCollab.FullPrimeWindowEndpoints.inverseSumMargins
