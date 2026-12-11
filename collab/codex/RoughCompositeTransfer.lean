import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Data.Nat.PrimeFin
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

open Finset

namespace GoldbachCollab.RoughCompositeTransfer

/-- Include at most k distinct primes in the finite inclusion-exclusion sum. -/
def truncatedSieve (s : Finset ℕ) (k : ℕ) : ℤ :=
  ∑ t ∈ s.powerset, if t.card ≤ k then (-1 : ℤ) ^ t.card else 0

theorem fullSieve (s : Finset ℕ) :
    (∑ t ∈ s.powerset, (-1 : ℤ) ^ t.card) = if s = ∅ then 1 else 0 := by
  have h := (Finset.prod_one_add (f := fun _ : ℕ => (-1 : ℤ)) s).symm
  by_cases hs : s = ∅
  · subst s
    simp
  · have hn : s.card ≠ 0 := Finset.card_ne_zero.mpr (Finset.nonempty_iff_ne_empty.mpr hs)
    simpa [hs, zero_pow hn] using h

/-- Sieving out smaller prime divisors selects the least prime factor exactly once. -/
theorem leastFactorSieve (n q : ℕ) :
    (if q ∈ n.primeFactors then
      (∑ t ∈ (n.primeFactors.filter (· < q)).powerset, (-1 : ℤ) ^ t.card) else 0) =
    (if q ∈ n.primeFactors ∧ (∀ r ∈ n.primeFactors, q ≤ r) then 1 else 0) := by
  have hmin : n.primeFactors.filter (· < q) = ∅ ↔ ∀ r ∈ n.primeFactors, q ≤ r := by
    rw [Finset.filter_eq_empty_iff]
    exact ⟨fun h r hr => le_of_not_gt (h hr), fun h r hr => not_lt.mpr (h r hr)⟩
  rw [fullSieve]
  by_cases hq : q ∈ n.primeFactors
  · rw [ite_eq_left hq]
    by_cases hm : ∀ r ∈ n.primeFactors, q ≤ r
    · rw [ite_eq_left (hmin.mpr hm), ite_eq_left (And.intro hq hm)]
    · rw [ite_eq_right (fun h => hm (hmin.mp h)), ite_eq_right (fun h => hm h.2)]
  · rw [ite_eq_right hq, ite_eq_right (fun h => hq h.1)]

/-- Multiplication by 2^k avoids division in the integer pointwise tail estimate. -/
theorem sieveTail (s : Finset ℕ) (k : ℕ) :
    (2 : ℤ) ^ k * |(if s = ∅ then 1 else 0) - truncatedSieve s k| ≤
      (2 : ℤ) ^ s.card * 2 ^ s.card := by
  let tail (t : Finset ℕ) : ℤ := if k < t.card then (-1 : ℤ) ^ t.card else 0
  have hsplit : (if s = ∅ then (1 : ℤ) else 0) - truncatedSieve s k =
      ∑ t ∈ s.powerset, tail t := by
    rw [← fullSieve, truncatedSieve, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun t _ => ?_
    by_cases ht : t.card ≤ k <;> simp [tail, ht]
  rw [hsplit]
  by_cases h : s.card ≤ k
  · have hz : (∑ t ∈ s.powerset, tail t) = 0 := by
      refine Finset.sum_eq_zero fun t ht => ?_
      have htk := (Finset.card_le_card (Finset.mem_powerset.mp ht)).trans h
      simp [tail, not_lt.mpr htk]
    rw [hz]
    simp
  · have hbound : |∑ t ∈ s.powerset, tail t| ≤ (2 : ℤ) ^ s.card := by
      calc
        _ ≤ ∑ t ∈ s.powerset, |tail t| := Finset.abs_sum_le_sum_abs _ _
        _ ≤ ∑ _t ∈ s.powerset, (1 : ℤ) := by
          refine Finset.sum_le_sum fun t _ => ?_
          by_cases ht : k < t.card <;> simp [tail, ht, abs_pow]
        _ = _ := by simp
    exact mul_le_mul (pow_le_pow_right₀ (by decide : (1 : ℤ) ≤ 2) (le_of_not_ge h))
      hbound (abs_nonneg _) (by positivity)

/-- The two exponents for the unequal prime factors add up to at most .493. -/
theorem bSlotBounds {n q h u : ℝ} (hn₀ : 73/1000 ≤ n) (hn₁ : n ≤ 74/1000)
    (hq : q ≤ 69/1000) (hh₀ : 14/100 ≤ h) (hh₁ : h ≤ 21/100)
    (hs : h + u ≤ 493/1000) :
    q + 2/10000 < n ∧
    2*n + h + 2*u < 1 - 8*(2/10000) ∧
    7/32 + n + q + 5*h + 2*u < 2 - 15*(2/10000) ∧
    (7/16)*(n + u - h) + n + q + 5*h + 2*u < 2 - 15*(2/10000) := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

theorem bSlotInnerBounds {n e h u d : ℝ} (hn₀ : 73/1000 ≤ n) (hn₁ : n ≤ 74/1000)
    (he : e ≤ 59/1000) (hh₀ : 163/1000 ≤ h) (hh₁ : h ≤ 175/1000)
    (hs : h + u ≤ 493/1000) (hd : d ≤ 24/1000) :
    e + 2/10000 < n ∧
    2*n + (h+d) + 2*u < 1 - 8*(2/10000) ∧
    7/32 + n + e + 5*(h+d) + 2*u < 2 - 15*(2/10000) ∧
    (7/16)*(n + u - (h+d)) + n + e + 5*(h+d) + 2*u < 2 - 15*(2/10000) := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

theorem pSlotBounds {n p a d : ℝ} (hn₀ : 449/1000 ≤ n) (hn₁ : n ≤ 450/1000)
    (hp : p ≤ 448/1000) (ha₁ : a ≤ 74/1000) (hd : d ≤ 24/1000) :
    p + 2/10000 < n ∧
    2*n + (a+d) < 1 - 8*(2/10000) ∧
    7/32 + n + p + 5*(a+d) < 2 - 15*(2/10000) ∧
    (7/16)*(n - (a+d)) + n + p + 5*(a+d) < 2 - 15*(2/10000) := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

theorem roughSplit (z n : ℕ) (hn : 1 < n) (hz : z < n) :
    (if (n.primeFactors.filter (· ≤ z)).Nonempty then (0 : ℤ) else 1) =
      (if n.Prime then 1 else 0) +
      (if 1 < n ∧ ¬n.Prime ∧ ¬(n.primeFactors.filter (· ≤ z)).Nonempty then 1 else 0) := by
  by_cases hp : n.Prime
  · simp [hp, hz]
  · by_cases hs : (n.primeFactors.filter (· ≤ z)).Nonempty <;> simp [hs, hn, hp]

/-- On the physical support a rough slot is the sum of its prime and composite indicators. -/
theorem doubleSwitch {ι : Type*} (rows : Finset ι) (w p b cP cb : ι → ℝ) :
    (∑ i ∈ rows, w i * p i * b i) - (∑ i ∈ rows, w i * cP i * cb i) =
    (∑ i ∈ rows, w i * (p i + cP i) * b i) -
    (∑ i ∈ rows, w i * cP i * (b i + cb i)) := by
  rw [← Finset.sum_sub_distrib, ← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl fun _ _ => by ring

end GoldbachCollab.RoughCompositeTransfer

#print axioms GoldbachCollab.RoughCompositeTransfer.fullSieve
#print axioms GoldbachCollab.RoughCompositeTransfer.leastFactorSieve
#print axioms GoldbachCollab.RoughCompositeTransfer.sieveTail
#print axioms GoldbachCollab.RoughCompositeTransfer.bSlotBounds
#print axioms GoldbachCollab.RoughCompositeTransfer.bSlotInnerBounds
#print axioms GoldbachCollab.RoughCompositeTransfer.pSlotBounds
#print axioms GoldbachCollab.RoughCompositeTransfer.roughSplit
#print axioms GoldbachCollab.RoughCompositeTransfer.doubleSwitch
