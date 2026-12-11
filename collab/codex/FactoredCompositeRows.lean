import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace GoldbachCollab.FactoredCompositeRows

/-- Remove the denominator in the cutoff for a divisor of the right quotient. -/
theorem movingCut {A n b c j Q : ℕ} (hb : 0 < b) (heq : A - n = b*c) :
    c*j ≤ Q ↔ (A-n)*j ≤ Q*b := by
  rw [heq, Nat.mul_assoc, Nat.mul_comm Q b]
  exact (Nat.mul_le_mul_left_iff hb).symm

/-- Express the exponent tests in the total prefix and the gap to the short column. -/
theorem exponentIdentities (nu r s w : ℚ) :
    2*nu + (w-s) + 2*(s-r) = w+s+2*(nu-r) ∧
    nu+r+5*(w-s)+2*(s-r) = 5*w-3*s+(nu-r) := by
  constructor <;> ring

/-- The two strict prefix bounds leave exactly the stated range in delta. -/
theorem smoothnessThreshold (δ η : ℚ) :
    (33/32+δ+η)/3 < 7/16-δ-2*(δ+η) ↔ (10/3)*δ+(7/3)*η < 3/32 := by
  constructor <;> intro h <;> linarith

theorem choosePositiveGap {δ : ℚ} (hδ : δ < 9/320) :
    ∃ η : ℚ, 0 < η ∧ (33/32+δ+η)/3 < 7/16-δ-2*(δ+η) := by
  refine ⟨(9/320-δ)/2, by linarith, ?_⟩
  exact (smoothnessThreshold _ _).mpr (by linarith)

def fits (nu q₁ q₂ q₃ : ℚ) : Prop :=
  q₁ < nu-1/100000 ∧
  2*nu+q₂+2*q₃ < 1-8/100000 ∧
  7/32+nu+q₁+5*q₂+2*q₃ < 2-15/100000 ∧
  (7/16)*(nu+q₃-q₂)+nu+q₁+5*q₂+2*q₃ < 2-15/100000

theorem smallPrimeProductFits {nu r s t : ℚ}
    (h₁ : 1/1000 ≤ nu-r) (h₂ : nu-r ≤ 26/1000)
    (h₃ : 57/160 ≤ s) (h₄ : s ≤ 61/160) (ht : t ≤ 9/16-s) :
    fits nu r t (s-r) := by
  unfold fits
  refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

theorem markedPrimePairFits {nu r t : ℚ}
    (hn₁ : 394/1000 ≤ nu) (hn₂ : nu ≤ 402/1000)
    (hr₁ : 378/1000 ≤ r) (hr₂ : r ≤ 386/1000) (ht : t ≤ 9/16-r) :
    fits nu r t 0 := by
  unfold fits
  refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

/-- An unsplit large prime is incompatible with these exponent tests at total 9/16. -/
theorem largePrimeObstruction {nu r t s : ℚ} (hr : 0 ≤ r)
    (hs : 0 ≤ s) (hw : r+t+s = 9/16)
    (hp : 7/16 ≤ r ∨ 7/16 ≤ t ∨ 7/16 ≤ s) : ¬ fits nu r t s := by
  rintro ⟨h₁, h₂, h₃, _⟩
  rcases hp with h | h | h <;> linarith

/-- When the larger part misses the first block, it fits below the second threshold. -/
theorem insertInSecond {r first big second : ℕ}
    (hr : r ≤ first) (hb : first < big) (hs : big*big ≤ second) :
    r*big < second := by
  have hpos : 0 < big := lt_of_le_of_lt (Nat.zero_le _) hb
  exact lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_right (lt_of_le_of_lt hr hb) hpos) hs

theorem largePartExample :
    2*(1/5 : ℚ) < 402/1000 ∧
    ((33/32 : ℚ)+1/100+1/1000)/3 < 402/1000 ∧
    (402/1000 : ℚ) < 7/16-1/100-2*(1/100+1/1000) := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

#print axioms movingCut
#print axioms exponentIdentities
#print axioms smoothnessThreshold
#print axioms choosePositiveGap
#print axioms smallPrimeProductFits
#print axioms markedPrimePairFits
#print axioms largePrimeObstruction
#print axioms insertInSecond
#print axioms largePartExample

end GoldbachCollab.FactoredCompositeRows
