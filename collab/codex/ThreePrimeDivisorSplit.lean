import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace GoldbachCollab.ThreePrimeDivisorSplit

theorem fullFirst {ν : ℚ} (hl : 252/1000 ≤ ν) (hu : ν ≤ 254/1000) :
    251/1000 < ν ∧ 2*ν+231/1000+2*(61/1000) ≤ 861/1000 ∧
    7/32+ν+542/1000+4*(231/1000)+61/1000 ≤ 7999/4000 := by
  constructor
  · linarith
  constructor <;> linarith

theorem fullSecond {ν : ℚ} (hl : 313/1000 ≤ ν) (hu : ν ≤ 315/1000) :
    312/1000 < ν ∧ 2*ν+231/1000 ≤ 861/1000 ∧
    7/32+ν+542/1000+4*(231/1000) ≤ 7999/4000 := by
  constructor
  · linarith
  constructor <;> linarith

theorem minBranch {ν ξ : ℚ} (hl : 265/1000 ≤ ν) (hu : ν ≤ 267/1000)
    (hd : 128/10000 ≤ ξ) (hs : ξ ≤ 1385/100000) :
    251/1000+ξ < ν ∧
    7/32+ν+542/1000+4*(231/1000)+(61/1000-ξ) ≤ 39999/20000 := by
  constructor <;> linarith

theorem maxBranch {ν ξ : ℚ} (hl : 2662/10000 ≤ ν) (hu : ν ≤ 268/1000)
    (hd : 1385/100000 < ξ) (hs : ξ ≤ 147/10000) :
    251/1000+ξ < ν ∧
    7/32+ν+542/1000+4*(231/1000)+(61/1000-ξ) ≤ 19999/10000 := by
  constructor <;> linarith

theorem otherConditions {ν s t : ℚ} (hn : ν ≤ 268/1000)
    (hs : s ≤ 231/1000) (hs' : 229/1000 ≤ s) (ht : t ≤ 482/10000) :
    2*ν+s+2*t ≤ 8634/10000 ∧ ν+t-s < 1/2 := by
  constructor <;> linarith

theorem prefixMargins :
    9*(68/10000 : ℚ) > 61/1000 ∧ 5*(128/10000 : ℚ) > 61/1000 ∧
    (59/1000 : ℚ)-8*(735/100000) = 2/10000 ∧
    (59/1000 : ℚ)-4*(147/10000) = 2/10000 := by norm_num

theorem twoSmallMarks {x y : ℚ} (hx : 68/10000 ≤ x) (hx' : x ≤ 735/100000)
    (hy : 68/10000 ≤ y) (hy' : y ≤ 735/100000) :
    136/10000 ≤ x+y ∧ x+y ≤ 147/10000 := by
  constructor <;> linarith

end GoldbachCollab.ThreePrimeDivisorSplit

#print axioms GoldbachCollab.ThreePrimeDivisorSplit.fullFirst
#print axioms GoldbachCollab.ThreePrimeDivisorSplit.fullSecond
#print axioms GoldbachCollab.ThreePrimeDivisorSplit.minBranch
#print axioms GoldbachCollab.ThreePrimeDivisorSplit.maxBranch
#print axioms GoldbachCollab.ThreePrimeDivisorSplit.otherConditions
#print axioms GoldbachCollab.ThreePrimeDivisorSplit.prefixMargins
#print axioms GoldbachCollab.ThreePrimeDivisorSplit.twoSmallMarks
