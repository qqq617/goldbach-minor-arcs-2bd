import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace GoldbachCollab.CompositeRightDivisors

theorem progressionGain {b s : ℚ} (hs : s ≤ 26/100) (h : 542/1000 < b+s) :
    (7/32)*(2*b+3*s-1) - (b+s-462/1000) < -(4/1000) := by linarith

theorem zeroTerm {b s p : ℚ} (hs : s ≤ 26/100) (h : 2*b+s < 1)
    (hp : p+s ≤ 542/1000) :
    2*b+p+3*s-2 < -(198/1000) := by linarith

theorem inducedSaving : -(2:ℚ)*(134/1000) = -(268/1000) := by norm_num

theorem countSlope {s h : ℚ} (hh : h ≤ s) : 2*s+h-s ≤ 2*s := by linarith

def Accepts (b s : ℚ) : Prop :=
  542/1000 < b+s ∧ 2*b+s < 1 ∧
    7/64 + b + 542/1000 + 4*s + max 0 (1/4-s) < 2

theorem interval {a b l u x y : ℚ} (ha : a ≤ x) (hb : x ≤ b)
    (hl : l ≤ y) (hu : y ≤ u)
    (hp : 542/1000 < a+l) (hd : 2*b+u < 1)
    (hs : 7/64 + b + 542/1000 + 4*u < 2)
    (hs' : 7/64 + b + 542/1000 + 3*u+1/4 < 2) : Accepts x y := by
  unfold Accepts
  constructor
  · linarith
  constructor
  · linarith
  rcases le_total (0 : ℚ) (1/4-y) with h | h
  · rw [max_eq_right h]
    linarith
  · rw [max_eq_left h]
    linarith

theorem interval1 {x y : ℚ} (ha : 3330/10000 ≤ x) (hb : x ≤ 3612/10000)
    (hl : 2100/10000 ≤ y) (hu : y ≤ 2450/10000) : Accepts x y := by
  apply interval ha hb hl hu <;> norm_num

theorem interval2 {x y : ℚ} (ha : 3920/10000 ≤ x) (hb : x ≤ 4222/10000)
    (hl : 1510/10000 ≤ y) (hu : y ≤ 1540/10000) : Accepts x y := by
  apply interval ha hb hl hu <;> norm_num

theorem interval3 {x y : ℚ} (ha : 3250/10000 ≤ x) (hb : x ≤ 3290/10000)
    (hl : 2180/10000 ≤ y) (hu : y ≤ 2540/10000) : Accepts x y := by
  apply interval ha hb hl hu <;> norm_num

theorem interval4 {x y : ℚ} (ha : 3840/10000 ≤ x) (hb : x ≤ 4005/10000)
    (hl : 1590/10000 ≤ y) (hu : y ≤ 1980/10000) : Accepts x y := by
  apply interval ha hb hl hu <;> norm_num

theorem interval5 {x y : ℚ} (ha : 3270/10000 ≤ x) (hb : x ≤ 3780/10000)
    (hl : 2180/10000 ≤ y) (hu : y ≤ 2310/10000) : Accepts x y := by
  apply interval ha hb hl hu <;> norm_num

theorem interval6 {x y : ℚ} (ha : 3170/10000 ≤ x) (hb : x ≤ 3840/10000)
    (hl : 2260/10000 ≤ y) (hu : y ≤ 2310/10000) : Accepts x y := by
  apply interval ha hb hl hu <;> norm_num

theorem interval7 {x y : ℚ} (ha : 3330/10000 ≤ x) (hb : x ≤ 3840/10000)
    (hl : 2100/10000 ≤ y) (hu : y ≤ 2310/10000) : Accepts x y := by
  apply interval ha hb hl hu <;> norm_num

end GoldbachCollab.CompositeRightDivisors

#print axioms GoldbachCollab.CompositeRightDivisors.progressionGain
#print axioms GoldbachCollab.CompositeRightDivisors.zeroTerm
#print axioms GoldbachCollab.CompositeRightDivisors.inducedSaving
#print axioms GoldbachCollab.CompositeRightDivisors.countSlope
#print axioms GoldbachCollab.CompositeRightDivisors.interval
#print axioms GoldbachCollab.CompositeRightDivisors.interval1
#print axioms GoldbachCollab.CompositeRightDivisors.interval2
#print axioms GoldbachCollab.CompositeRightDivisors.interval3
#print axioms GoldbachCollab.CompositeRightDivisors.interval4
#print axioms GoldbachCollab.CompositeRightDivisors.interval5
#print axioms GoldbachCollab.CompositeRightDivisors.interval6
#print axioms GoldbachCollab.CompositeRightDivisors.interval7
