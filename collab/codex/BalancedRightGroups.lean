import Mathlib.Algebra.BigOperators.Associated
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace GoldbachCollab.BalancedRightGroups

/-- Keep the full prime powers on the selected side of a cutoff. -/
def part (n : ℕ) (keep : ℕ → Prop) [DecidablePred keep] : ℕ :=
  ∏ p ∈ n.primeFactors.filter keep, p ^ n.factorization p

theorem split (n z : ℕ) (hn : n ≠ 0) :
    part n (· ≤ z) * part n (fun p => ¬ p ≤ z) = n := by
  exact (Finset.prod_filter_mul_prod_filter_not n.primeFactors (· ≤ z)
    (fun p => p ^ n.factorization p)).trans (Nat.prod_primeFactors_pow_factorization hn).symm

theorem selectedPrime {n p : ℕ} {keep : ℕ → Prop} [DecidablePred keep]
    (hp : p.Prime) (hd : p ∣ part n keep) : keep p := by
  obtain ⟨r, hr, hpow⟩ := (Prime.dvd_finsetProd_iff (S := n.primeFactors.filter keep)
    hp.prime (fun r => r ^ n.factorization r)).mp hd
  obtain ⟨hmem, hkeep⟩ := Finset.mem_filter.mp hr
  have heq := (Nat.prime_dvd_prime_iff_eq hp (Nat.prime_of_mem_primeFactors hmem)).mp
    (hp.dvd_of_dvd_pow hpow)
  exact heq.symm ▸ hkeep

theorem coprimeParts (n z : ℕ) :
    (part n (· ≤ z)).Coprime (part n (fun p => ¬ p ≤ z)) := by
  refine Nat.coprime_of_dvd fun p hp hlow hhigh => ?_
  have hlo : p ≤ z := selectedPrime (keep := (· ≤ z)) hp hlow
  have hhi : ¬ p ≤ z := selectedPrime (keep := fun r => ¬ r ≤ z) hp hhigh
  exact hhi hlo

theorem regroup (a x₁ x₂ x₃ z : ℕ) (h₃ : x₃ ≠ 0) :
    (a * part x₃ (fun p => ¬ p ≤ z)) * (part x₃ (· ≤ z) * x₁ * x₂) =
      a * x₁ * x₂ * x₃ := by
  calc
    _ = a * x₁ * x₂ * (part x₃ (· ≤ z) * part x₃ (fun p => ¬ p ≤ z)) := by ring
    _ = _ := by rw [split x₃ z h₃]

/-- The nominal short exponent can lose at most 1/500 to the small-prime part. -/
theorem shortExponent {a t d : ℝ} (ha₀ : 99/1000 ≤ a) (ha₁ : a ≤ 101/1000)
    (ht₀ : 299/1000 ≤ t) (ht₁ : t ≤ 301/1000) (hd₀ : 0 ≤ d) (hd₁ : d ≤ 1/500) :
    396/1000 ≤ a+t-d ∧ a+t-d ≤ 402/1000 :=
  ⟨by linarith, by linarith⟩

/-- Four strict margins in Lichtman's Proposition 5.2, with room for dyadic endpoints. -/
theorem dispersion {n q₁ q₂ q₃ : ℝ} (hn₀ : 395/1000 ≤ n) (hn₁ : n ≤ 403/1000)
    (h₁ : q₁ ≤ 392/1000) (h₂ : q₂ ≤ 62/1000)
    (h₃ : q₃ ≤ 62/1000) :
    q₁ < n - 1/10000 ∧ 2*n + q₂ + 2*q₃ < 1 - 8/10000 ∧
    7/32 + n + q₁ + 5*q₂ + 2*q₃ < 2 - 15/10000 ∧
    2*(7/32)*(n+q₃-q₂) + n + q₁ + 5*q₂ + 2*q₃ < 2 - 15/10000 := by
  exact ⟨by linarith, by linarith, by linarith, by linarith⟩

theorem originalCutoffs {b a e : ℝ} (hb₀ : 448/1000 ≤ b) (hb₁ : b ≤ 452/1000)
    (ha : 99/1000 ≤ a) (he₀ : 59/1000 ≤ e) (he₁ : e ≤ 61/1000) :
    7/16 < b ∧ b < 29/64 ∧ 1/2-b < e ∧ (4-7*b-5*a)/8 < e ∧ e < 1/16 :=
  ⟨by linarith, by linarith, by linarith, by linarith, by linarith⟩

/-- Merge the original Mobius column with the smaller right group; the third modulus is 1. -/
theorem mergedInterval {t : ℝ} (lo : 5/100 < t) (hi : t < 14/100) :
    let n : ℝ := 40/100
    let y := 45/100-t
    let r := 6/100+t
    y < n ∧ 2*n+r < 1 ∧ 7/32+n+y+5*r < 2 ∧ 2*(7/32)*(n-r)+n+y+5*r < 2 := by
  dsimp
  exact ⟨by linarith, by linarith, by linarith, by linarith⟩

end GoldbachCollab.BalancedRightGroups

#print axioms GoldbachCollab.BalancedRightGroups.split
#print axioms GoldbachCollab.BalancedRightGroups.selectedPrime
#print axioms GoldbachCollab.BalancedRightGroups.coprimeParts
#print axioms GoldbachCollab.BalancedRightGroups.regroup
#print axioms GoldbachCollab.BalancedRightGroups.shortExponent
#print axioms GoldbachCollab.BalancedRightGroups.dispersion
#print axioms GoldbachCollab.BalancedRightGroups.originalCutoffs
#print axioms GoldbachCollab.BalancedRightGroups.mergedInterval
