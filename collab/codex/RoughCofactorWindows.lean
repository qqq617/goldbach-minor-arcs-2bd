import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace GoldbachCollab.RoughCofactorWindows

/-- A cutoff in the original divisor, with any real coefficients. -/
def divisorPrefix (w : ℕ → ℝ) (U n : ℕ) : ℝ :=
  ∑ e ∈ Finset.Icc 1 U, if e ∣ n then w e else 0

theorem prefix_prime_mul (w : ℕ → ℝ) {U b : ℕ} (hb : U < b)
    (hp : b.Prime) (c : ℕ) : divisorPrefix w U (c * b) = divisorPrefix w U c := by
  unfold divisorPrefix
  refine Finset.sum_congr rfl ?_
  intro e he
  obtain ⟨he₁, heU⟩ := Finset.mem_Icc.mp he
  have hc : e.Coprime b :=
    (Nat.coprime_of_lt_prime (by omega : e ≠ 0) (lt_of_le_of_lt heU hb) hp).symm
  simp only [hc.dvd_mul_right]

/-- The actual right prime row minus its reciprocal mean in the official leaf. -/
theorem physicalPrimeSplit (w : ℕ → ℝ) {U b : ℕ} (hb : U < b)
    (hp : b.Prime) (m : ℕ) :
    (if b ∣ m then divisorPrefix w U (m / b) else 0) - divisorPrefix w U m / b =
      divisorPrefix w U m * ((if b ∣ m then (1 : ℝ) else 0) - 1 / b) := by
  by_cases hm : b ∣ m
  · have h : divisorPrefix w U (m / b) = divisorPrefix w U m := by
      calc
        _ = divisorPrefix w U (m / b * b) := (prefix_prime_mul w hb hp _).symm
        _ = _ := by rw [Nat.div_mul_cancel hm]
    simp only [ite_eq_left hm, h, div_eq_mul_inv]
    ring
  · simp only [ite_eq_right hm, div_eq_mul_inv]
    ring

theorem lineInvariant (r c b₀ w₀ k : ℤ) :
    r * (w₀ - c*k) + c * (b₀ + r*k) = r*w₀ + c*b₀ := by ring

/-- After writing the shift and left input as multiples of g, cancel it exactly. -/
theorem sharedModulus {g : ℤ} (hg : g ≠ 0) (b j a n : ℤ) :
    b*(g*j) ∣ g*a - g*n ↔ b*j ∣ a-n := by
  constructor
  · rintro ⟨t, ht⟩
    refine ⟨t, ?_⟩
    have hz : g * (a-n-b*j*t) = 0 := by linear_combination ht
    exact sub_eq_zero.mp ((mul_eq_zero.mp hz).resolve_left hg)
  · rintro ⟨t, ht⟩
    exact ⟨t, by linear_combination g*ht⟩

/-- The two excluded residues at every good sieve prime are distinct. -/
theorem distinctSieveRoots {K : Type*} [Field K] {r c b₀ w₀ A : K}
    (hr : r ≠ 0) (hc : c ≠ 0) (hA : A ≠ 0) (h : r*w₀ + c*b₀ = A) :
    -b₀ / r ≠ w₀ / c := by
  intro same
  have eq := (div_eq_div_iff hr hc).mp same
  apply hA
  rw [← h]
  linear_combination -eq

theorem shortPrimeMargins {η tag t u : ℝ} (hη : 0 < η) (htag : tag ≤ η/100)
    (hsmall : tag ≤ 1/1000) (ht : t ≤ 15/32 - η) (hu : u ≤ 1/16) :
    tag + 2*t + u ≤ 1 - η ∧ 3*tag/2 + 7*t/4 + 2*u ≤ 19/20 := by
  constructor <;> linarith

/-- Sum the analytic estimate over an arbitrary selected set of scale pairs. -/
theorem sumWindows {ι : Type*} (windows : Finset ι) (mass : ι → ℝ)
    {L A C d β ε : ℝ} (hL : 0 < L) (hA : 0 ≤ A) (hC : 0 ≤ C)
    (hc : (windows.card : ℝ) ≤ L^(1+β))
    (h : ∀ i ∈ windows, mass i ≤ C*A*L^(-1-d+ε)) :
    ∑ i ∈ windows, mass i ≤ C*A*L^(-d+β+ε) := by
  have hpow : L^(1+β) * L^(-1-d+ε) = L^(-d+β+ε) := by
    rw [← Real.rpow_add hL]
    congr 1
    ring
  calc
    _ ≤ ∑ _i ∈ windows, C*A*L^(-1-d+ε) := Finset.sum_le_sum h
    _ = (windows.card : ℝ) * (C*A*L^(-1-d+ε)) := by simp [nsmul_eq_mul]
    _ ≤ L^(1+β) * (C*A*L^(-1-d+ε)) := mul_le_mul_of_nonneg_right hc (by positivity)
    _ = C*A*(L^(1+β) * L^(-1-d+ε)) := by ring
    _ = _ := by rw [hpow]

#print axioms prefix_prime_mul
#print axioms physicalPrimeSplit
#print axioms lineInvariant
#print axioms sharedModulus
#print axioms distinctSieveRoots
#print axioms shortPrimeMargins
#print axioms sumWindows

end GoldbachCollab.RoughCofactorWindows
