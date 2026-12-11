import Mathlib.NumberTheory.ArithmeticFunction.Moebius
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace GoldbachCollab.EndpointPrimeResiduals

open ArithmeticFunction

def mobiusPrefix (D n : ℕ) : ℤ :=
  ∑ d ∈ (Finset.Icc 1 D).filter (fun d => d ∣ n), moebius d

theorem completePrefix {D n : ℕ} (hn : 0 < n) (hD : n ≤ D) :
    mobiusPrefix D n = if n = 1 then 1 else 0 := by
  have heq : (Finset.Icc 1 D).filter (fun d => d ∣ n) = n.divisors := by
    ext d
    simp only [Finset.mem_filter, Finset.mem_Icc, Nat.mem_divisors]
    constructor
    · intro h
      exact ⟨h.2, hn.ne'⟩
    · rintro ⟨hd, _⟩
      exact ⟨⟨Nat.pos_of_dvd_of_pos hd hn, (Nat.le_of_dvd hn hd).trans hD⟩, hd⟩
  rw [mobiusPrefix, heq, ← coe_mul_zeta_apply, moebius_mul_coe_zeta, ArithmeticFunction.one_apply]

theorem removeLargePrime {D p : ℕ} (hp : p.Prime) (hD : D < p) (u : ℕ) :
    mobiusPrefix D (u*p) = mobiusPrefix D u := by
  have heq : (Finset.Icc 1 D).filter (fun d => d ∣ u*p) =
      (Finset.Icc 1 D).filter (fun d => d ∣ u) := by
    apply Finset.filter_congr
    intro d hd
    obtain ⟨hpos, hle⟩ := Finset.mem_Icc.mp hd
    have hc : d.Coprime p :=
      (Nat.coprime_of_lt_prime (by omega : d ≠ 0) (lt_of_le_of_lt hle hD) hp).symm
    exact hc.dvd_mul_right
  simp only [mobiusPrefix, heq]

/-- The prime indicator minus its model vanishes if the complementary factor fits the cutoff. -/
theorem residualVanishes {D p u : ℕ} (hp : p.Prime) (hD : D < p)
    (hu : 0 < u) (hsmall : u ≤ D) :
    (if (u*p).Prime then (1 : ℤ) else 0) - mobiusPrefix D (u*p) = 0 := by
  rw [removeLargePrime hp hD, completePrefix hu hsmall]
  by_cases h : u = 1
  · simp [h, hp]
  · simp [h, Nat.not_prime_mul h hp.ne_one]

theorem quotientFitsCutoff {w u p A Q : ℕ} (hw : 0 < w)
    (hm : w*u*p ≤ A) (hp : A < Q*p) : u ≤ Q/w := by
  apply (Nat.le_div_iff_mul_le hw).mpr
  have h : w*u < Q := Nat.lt_of_mul_lt_mul_right (lt_of_le_of_lt hm hp)
  simpa [Nat.mul_comm] using h.le

/-- The signed three model terms leave the product of the two prime residuals. -/
theorem twoPrimeResiduals {R : Type*} [CommRing R] (p b l r : R) :
    p*b - (l*b + p*r - l*r) = (p-l)*(b-r) := by ring

theorem dispersionMargins {θ : ℚ} (h : θ ≤ 51/100) :
    33*(θ+1/500) + 36*(1/1000) < 17 ∧ 15*(θ+1/500) + 15*(1/1000) < 8 := by
  constructor <;> linarith

#print axioms completePrefix
#print axioms removeLargePrime
#print axioms residualVanishes
#print axioms quotientFitsCutoff
#print axioms twoPrimeResiduals
#print axioms dispersionMargins

end GoldbachCollab.EndpointPrimeResiduals
