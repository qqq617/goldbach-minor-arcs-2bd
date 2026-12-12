import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace GoldbachCollab.ThirdAndFifthOrders

theorem sixthAndThird :
    (801/1000 : ℚ) < 6*(134/1000) ∧
    (801/2000 : ℚ) < 3*(134/1000) ∧
    (801/1000 : ℚ)-4*(134/1000) = 265/1000 := by norm_num

theorem shortWeights :
    (1:ℤ)-3 = -2 ∧ (1:ℤ)-5+10 = 6 ∧ -(1-5+10:ℤ) = 3*(1-3:ℤ) := by norm_num

theorem combination (x y : ℚ) : -( -2*x + 6*y) = 2*(x-3*y) := by ring

theorem scaleSplit {ν γ : ℚ} (hγ : γ ≤ 61/1000) :
    (ν ≤ 67/1000 → ν+γ ≤ 128/1000) ∧ (67/1000 < ν → γ+6/1000 < ν) := by
  constructor <;> intro h <;> linarith

theorem smallFrequency {t e b : ℚ} (ht : 0 ≤ t) (he : 59/1000 ≤ e)
    (hb : 479/1000 ≤ b) :
    (8*(7/64))*t + 17/1000 ≤ t + e + 2*b - 1 := by linarith

theorem ramanujanRatio {t e b : ℚ} (ht : t ≤ 134/1000) (he : e ≤ 61/1000)
    (hb : 479/1000 ≤ b) : 2*(t+e)-b ≤ -(89/1000) := by linarith

theorem squaredRatio (t e b θ : ℚ) :
    θ + 2*b + 2*t + 2*t + 4*t + 2*(3*t+e+2*b-1) - 2*(2*b+4*t)
    = -2+θ+2*b+2*e+6*t := by ring

theorem lowerRange {t e b : ℚ} (ht : t ≤ 125/1000) (he : e ≤ 61/1000)
    (hb : b ≤ 481/1000) :
    -2+7/64+2*b+2*e+6*t+(1/2-4*t)/2 ≤ -(453/8000) := by linarith

theorem upperRange {t e b : ℚ} (ht : t ≤ 134/1000) (he : e ≤ 61/1000)
    (hb : b ≤ 481/1000) :
    -2+7/64+2*b+2*e+6*t ≤ -(21/8000) := by linarith

end GoldbachCollab.ThirdAndFifthOrders

#print axioms GoldbachCollab.ThirdAndFifthOrders.sixthAndThird
#print axioms GoldbachCollab.ThirdAndFifthOrders.shortWeights
#print axioms GoldbachCollab.ThirdAndFifthOrders.combination
#print axioms GoldbachCollab.ThirdAndFifthOrders.scaleSplit
#print axioms GoldbachCollab.ThirdAndFifthOrders.smallFrequency
#print axioms GoldbachCollab.ThirdAndFifthOrders.ramanujanRatio
#print axioms GoldbachCollab.ThirdAndFifthOrders.squaredRatio
#print axioms GoldbachCollab.ThirdAndFifthOrders.lowerRange
#print axioms GoldbachCollab.ThirdAndFifthOrders.upperRange
