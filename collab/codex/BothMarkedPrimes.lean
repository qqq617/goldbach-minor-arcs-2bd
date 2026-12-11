import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace GoldbachCollab.BothMarkedPrimes

/-- The two inverses and their difference in the common modulus of (6). -/
theorem mergedInverse {Z : Type*} [CommRing Z]
    (r₁ r₂ s₁ s₂ k i a a' : Z) (hi : (r₁*r₂*k)*i = 1) :
    (r₁*k)*(r₂*i) = 1 ∧ (r₂*k)*(r₁*i) = 1 ∧
    (a*(r₂*s₂)-a'*(r₁*s₁))*i = a*s₂*(r₂*i)-a'*s₁*(r₁*i) := by
  refine ⟨?_, ?_, ?_⟩
  · calc
      (r₁*k)*(r₂*i) = (r₁*r₂*k)*i := by ring
      _ = 1 := hi
  · calc
      (r₂*k)*(r₁*i) = (r₁*r₂*k)*i := by ring
      _ = 1 := hi
  · ring

/-- If the difference is coprime to the marked pair, both primes survive reduction. -/
theorem marksDivideReducedDenominator (p q j d f : ℕ) (hf : Nat.Coprime (p*q) f) :
    p*q ∣ (p*q*(j*d)) / Nat.gcd f (p*q*(j*d)) := by
  let X := p*q*(j*d)
  have hG := Nat.gcd_dvd_right f X
  have hcop := Nat.Coprime.of_dvd_right (Nat.gcd_dvd_left f X) hf
  change p*q ∣ X / Nat.gcd f X
  apply hcop.dvd_of_dvd_mul_left
  rw [Nat.mul_div_cancel' hG]
  exact ⟨j*d, rfl⟩

/-- At a collision of reduced slopes the first nonzero frequency is a multiple
    of its denominator divided by the common divisor of both denominators.
    Absolute values suffice for the divisibility assertion. -/
theorem denominatorDividesFrequency (b b' F F' h h' : ℕ)
    (hb : 0 < b) (hF : Nat.Coprime b F) (he : F*h*b' = F'*h'*b) :
    b / Nat.gcd b b' ∣ h := by
  have hd : b ∣ F*(b'*h) := by
    refine ⟨F'*h', ?_⟩
    calc
      F*(b'*h) = F*h*b' := by ring
      _ = F'*h'*b := he
      _ = b*(F'*h') := by ring
  have hdiv : b ∣ b'*h := hF.dvd_of_dvd_mul_left hd
  have hg := Nat.gcd_pos_of_pos_left b' hb
  have h₁ := Nat.mul_div_cancel' (Nat.gcd_dvd_left b b')
  have h₂ := Nat.mul_div_cancel' (Nat.gcd_dvd_right b b')
  have hmul : Nat.gcd b b' * (b / Nat.gcd b b') ∣
      Nat.gcd b b' * ((b' / Nat.gcd b b') * h) := by
    simpa only [← Nat.mul_assoc, h₁, h₂] using hdiv
  exact (Nat.coprime_div_gcd_div_gcd (m := b) (n := b') hg).dvd_of_dvd_mul_left
    (Nat.dvd_of_mul_dvd_mul_left hg hmul)

/-- Exponents in (8) with the divisor loss chosen as N^(4/16). -/
theorem diagonalBudget (ρ β n g : ℚ) (hB : 2*ρ ≤ 1) (hg : g ≤ n/8) :
    let m := 1-g-n
    let h := 2*ρ+2*β-m
    n/4+h-2*n-2*β ≤ -5*n/8 := by
  dsimp
  linarith

theorem exceptionalSpectrumBudget (β θ : ℚ) :
    (1/2+2*β) + 2*θ*(1+β) + (1-θ)*4*β + (1-2*θ)*(1/2+2*β) =
      1+θ+(8-6*θ)*β := by ring

theorem endpointSpectralMargin {β : ℚ} (hp : β ≤ 1/16) :
    -1+7/32+8*β ≤ -(9/32) := by linarith

theorem variableModulusBudget (ρ t θ : ℚ) :
    (ρ+2*t)+2*θ*(2*ρ+t)+(1-θ)*4*t+(1-2*θ)*(ρ+2*t) =
      (2+2*θ)*ρ+(8-6*θ)*t ∧
    (θ+2*ρ+2*(2*ρ-1)+16*t)-(4*ρ+8*t) = -2+θ+2*ρ+8*t := by
  constructor <;> ring

theorem wholePrimeWindowMargin {ρ β n : ℚ} (hb : 2*ρ ≤ 1)
    (hp : β ≤ 1/16) (hn : n ≤ 1/32) :
    -2+7/32+2*ρ+8*(β+n) ≤ -(1/32) := by linarith

#print axioms mergedInverse
#print axioms marksDivideReducedDenominator
#print axioms denominatorDividesFrequency
#print axioms diagonalBudget
#print axioms exceptionalSpectrumBudget
#print axioms endpointSpectralMargin
#print axioms variableModulusBudget
#print axioms wholePrimeWindowMargin

end GoldbachCollab.BothMarkedPrimes
