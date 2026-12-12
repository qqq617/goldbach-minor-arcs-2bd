import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace GoldbachCollab.OddRemainderPairs

theorem recoverShared {l m δ f : ℤ} (hd : δ ≠ 0) (hf : f ≠ 0)
    (he : l*δ*f = m*δ*f) : l = m :=
  mul_right_cancel₀ hd (mul_right_cancel₀ hf he)

theorem shortSieve {ν γ : ℚ} (hu : ν ≤ 55/1000) (he : γ ≤ 61/1000) :
    ν+γ ≤ 116/1000 := by linarith

theorem sharedGap {ν γ : ℚ} (hu : 612/10000 ≤ ν) (he : γ ≤ 61/1000) :
    γ + 2/10000 ≤ ν := by linarith

theorem pairSlots {a b : ℚ} (ha : 55/1000 < a) (hb : a ≤ b)
    (hs : a+b ≤ 116/1000) : b < 61/1000 ∧ 110/1000 < a+b := by
  constructor <;> linarith

theorem shortPairError : (61/1000 : ℚ)-2*(55/1000) = -(49/1000) := by norm_num

theorem phaseLength (ν j p β : ℚ) :
    (ν-p)+(p+2*β+2*j+ν-1)-2*(ν+j) = 2*β-1 := by ring

theorem diagonalGap {β : ℚ} (hb : β ≤ 481/1000) :
    2*β-1 ≤ -(38/1000) := by linarith

theorem spectrumIdentity (β t e θ : ℚ) :
    θ+2*β+8*t+2*(2*β+3*t+e-1)-2*(2*β+4*t) = -2+θ+2*β+6*t+2*e := by ring

theorem sparseMargin {β t e : ℚ} (hb : β ≤ 481/1000) (ht : t ≤ 116/1000)
    (he : e ≤ 61/1000) :
    -2+7/32+2*β+6*t+2*e ≤ -(1/800) := by linarith

theorem exceptionalDivisor {β e t : ℚ} (hb : 479/1000 ≤ β) (he : 59/1000 ≤ e)
    (ht : 0 ≤ t) : 4*(7/32)*t+17/1000 ≤ t+e+2*β-1 := by linarith

theorem pairCount {x : ℚ} (hx : x ≤ 801/1000) :
    x < 55/1000 + 7*(116/1000) ∧ x < 7*(116/1000) ∧
    13*(612/10000 : ℚ) < 799/1000 := by
  constructor
  · linarith
  constructor
  · linarith
  · norm_num

end GoldbachCollab.OddRemainderPairs

#print axioms GoldbachCollab.OddRemainderPairs.recoverShared
#print axioms GoldbachCollab.OddRemainderPairs.shortSieve
#print axioms GoldbachCollab.OddRemainderPairs.sharedGap
#print axioms GoldbachCollab.OddRemainderPairs.pairSlots
#print axioms GoldbachCollab.OddRemainderPairs.shortPairError
#print axioms GoldbachCollab.OddRemainderPairs.phaseLength
#print axioms GoldbachCollab.OddRemainderPairs.diagonalGap
#print axioms GoldbachCollab.OddRemainderPairs.spectrumIdentity
#print axioms GoldbachCollab.OddRemainderPairs.sparseMargin
#print axioms GoldbachCollab.OddRemainderPairs.exceptionalDivisor
#print axioms GoldbachCollab.OddRemainderPairs.pairCount
