import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.NumberTheory.ArithmeticFunction.Moebius
import Mathlib.Tactic.Ring

namespace GoldbachCollab.CofactorCutoffDifferences

/-- Successively take the differences associated to the selected prime divisors. -/
def divisorDifference {R : Type*} [Sub R] : List ℕ → (ℕ → R) → ℕ → R
  | [], f, d => f d
  | p :: ps, f, d => divisorDifference ps f d - divisorDifference ps f (d * p)

def cutoff (U d : ℕ) : ℤ := if d ≤ U then 1 else 0

private theorem le_mul_factor {p : ℕ} (hp : 0 < p) (d : ℕ) : d ≤ d * p := by
  simpa using Nat.mul_le_mul_left d (show 1 ≤ p from hp)

theorem differenceAboveCutoff (ps : List ℕ) (hpos : ∀ p ∈ ps, 0 < p)
    {U d : ℕ} (hd : U < d) : divisorDifference ps (cutoff U) d = 0 := by
  induction ps generalizing d with
  | nil => simp [divisorDifference, cutoff, Nat.not_le_of_lt hd]
  | cons p ps ih =>
    have hp : 0 < p := hpos p (by simp)
    have ht : ∀ q ∈ ps, 0 < q := fun q hq => hpos q (by simp [hq])
    simp only [divisorDifference, ih ht hd, ih ht (lt_of_lt_of_le hd (le_mul_factor hp d)),
      sub_self]

theorem differenceBelowFullProduct (ps : List ℕ) (hpos : ∀ p ∈ ps, 0 < p)
    {U d : ℕ} (hd : d * ps.prod ≤ U) :
    divisorDifference ps (cutoff U) d = if ps = [] then 1 else 0 := by
  induction ps generalizing d with
  | nil =>
    have h : d ≤ U := by simpa using hd
    simp [divisorDifference, cutoff, h]
  | cons p ps ih =>
    have hp : 0 < p := hpos p (by simp)
    have ht : ∀ q ∈ ps, 0 < q := fun q hq => hpos q (by simp [hq])
    have h₁ : d * ps.prod ≤ U := by
      refine (le_mul_factor hp (d * ps.prod)).trans ?_
      simpa [Nat.mul_comm, Nat.mul_left_comm, Nat.mul_assoc] using hd
    have h₂ : (d * p) * ps.prod ≤ U := by simpa [Nat.mul_assoc] using hd
    simp [divisorDifference, ih ht h₁, ih ht h₂]

theorem nonzeroCutoffWindow {ps : List ℕ} (hne : ps ≠ [])
    (hpos : ∀ p ∈ ps, 0 < p) {U d : ℕ} (hn : divisorDifference ps (cutoff U) d ≠ 0) :
    d ≤ U ∧ U < d * ps.prod := by
  constructor
  · by_contra! hd
    exact hn (differenceAboveCutoff ps hpos hd)
  · by_contra! hd
    exact hn (by simpa [hne] using differenceBelowFullProduct ps hpos hd)

theorem onePrimeWindow {p : ℕ} (hp : 0 < p) (U d : ℕ) :
    divisorDifference [p] (cutoff U) d = if d ≤ U ∧ U < d * p then 1 else 0 := by
  by_cases hd : d ≤ U
  · by_cases hp' : d*p ≤ U
    · simp [divisorDifference, cutoff, hd, hp', Nat.not_lt_of_ge hp']
    · simp [divisorDifference, cutoff, hd, hp', Nat.lt_of_not_ge hp']
  · have hp' : ¬ d*p ≤ U := fun h => hd ((le_mul_factor hp d).trans h)
    simp [divisorDifference, cutoff, hd, hp']

open ArithmeticFunction in
/-- For a positive prime-power exponent, the actual Möbius coefficients leave one difference. -/
theorem moebiusPrimePowerSlice {p d : ℕ} (hp : p.Prime) (hcop : d.Coprime p)
    (k U : ℕ) :
    (∑ j ∈ Finset.range (k + 2), moebius (d * p^j) * cutoff U (d * p^j)) =
      moebius d * divisorDifference [p] (cutoff U) d := by
  have hz (j : ℕ) (hj : 2 ≤ j) : moebius (d * p^j) * cutoff U (d * p^j) = 0 := by
    have hc : d.Coprime (p^j) := hcop.pow_right j
    rw [isMultiplicative_moebius.map_mul_of_coprime hc,
      moebius_apply_prime_pow hp (by omega), ite_eq_right (by omega), mul_zero, zero_mul]
  induction k with
  | zero =>
    simp [Finset.sum_range_succ, divisorDifference, isMultiplicative_moebius.map_mul_of_coprime hcop,
      moebius_apply_prime hp, sub_eq_add_neg, mul_add]
  | succ k ih =>
    rw [show k + 1 + 2 = (k + 2) + 1 by omega, Finset.sum_range_succ, ih, hz (k+2) (by omega),
      add_zero]

/-- On a multiplicative Mellin test each hard-cutoff difference becomes one factor. -/
theorem multiplicativeTest {R : Type*} [CommRing R] (f : ℕ → R)
    (hmul : ∀ m n, f (m*n) = f m * f n) (ps : List ℕ) (d : ℕ) :
    divisorDifference ps f d = f d * (ps.map (fun p => 1 - f p)).prod := by
  induction ps generalizing d with
  | nil => simp [divisorDifference]
  | cons p ps ih =>
    simp only [divisorDifference, List.map_cons, List.prod_cons, ih, hmul]
    ring

theorem simultaneousApproximation (a c u v : ℝ) :
    |(a + u) * (c + v) - a * c| ≤ |u| * |c| + |a| * |v| + |u| * |v| := by
  rw [show (a + u) * (c + v) - a * c = u*c + a*v + u*v by ring]
  calc
    _ ≤ |u*c + a*v| + |u*v| := abs_add_le _ _
    _ ≤ (|u*c| + |a*v|) + |u*v| := add_le_add (abs_add_le _ _) le_rfl
    _ = _ := by simp only [abs_mul]

#print axioms differenceAboveCutoff
#print axioms differenceBelowFullProduct
#print axioms nonzeroCutoffWindow
#print axioms onePrimeWindow
#print axioms moebiusPrimePowerSlice
#print axioms multiplicativeTest
#print axioms simultaneousApproximation

end GoldbachCollab.CofactorCutoffDifferences
