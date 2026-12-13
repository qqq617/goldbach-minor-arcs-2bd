import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Int.ModEq
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge


theorem lc_free (x y w p e q : ℝ) (hx : 0.13938 ≤ x) (hxy : x ≤ y)
    (hw : 0.3746 ≤ w) (hs : y+w ≤ q+0.0005)
    (hp : p ≤ 0.5) (he : e ≤ 0.0625) (hq : q = p+e) :
    let h := q-w
    let t := x+e
    0.10 ≤ h ∧ h+0.0002 ≤ t ∧ t ≤ 0.30 ∧ q+w ≤ 0.9862 ∧
    3*t+h ≤ 0.9998 ∧ t+h ≤ 0.4998 ∧ 4*t+q+w ≤ 1.9998 ∧
    2*t+q+w ≤ 1.4998 := by
  dsimp
  constructor
  · linarith
  exact ⟨by linarith, by linarith, by linarith, by linarith, by linarith,
    by linarith, by linarith⟩

theorem lc_largest (x y z w q : ℝ) (hx : 0.13938 ≤ x) (hxy : x ≤ y)
    (hw : 0.3746 ≤ w) (hs : y+w ≤ q+0.0005) (hq : q ≤ 0.5625)
    (ht : x+y+z+w = 1) :
    w-0.126 ≤ z ∧ w ≤ 0.42362 ∧ z ≤ 0.34664 ∧
      (0.41814 ≤ w → 0.29214 ≤ z) := by
  exact ⟨by linarith, by linarith, by linarith, by intro h; linarith⟩

theorem lc_pair (a b c d k q : ℝ)
    (ha : 0.13938 ≤ a) (hab : a ≤ b) (hbc : b ≤ c)
    (hd : d ≤ 0.2774) (hk : k ≤ 0.34664) (ht : a+b+c+d+k = 1)
    (hq : 0.529 ≤ q) (hn : q+0.0002 ≤ d+k) :
    let f := d+k-q
    0.00015 ≤ f ∧ 3*f+2*q-1-d ≤ -0.0002 ∧
    q+1.25*f+d/2 ≤ 0.7498 ∧ q+f+1.5*d ≤ 0.9998 := by
  dsimp
  exact ⟨by linarith, by linarith, by linarith, by linarith⟩

theorem lc_top_two (x y r s q : ℝ)
    (hxy : x ≤ y) (hr : 0.13938 ≤ r) (hw : 0.3746 ≤ r+s) (hy0 : 0.13938 ≤ y)
    (hy : y+r+s ≤ q+0.0005) (hq : q ≤ 0.5625) :
    max (max (x+y) (y+s)) (r+s) ≤ 0.42362 := by
  simp only [max_le_iff]
  exact ⟨⟨by linarith, by linarith⟩,by linarith⟩

theorem lc_triple (a b c d k q : ℝ)
    (ha : 0.13938 ≤ a) (hbc : b ≤ c) (hcd : c ≤ d)
    (hk : 0.27475 ≤ k) (ht : a+b+c+d+k = 1)
    (hs : c+d ≤ 0.42362) (hq : q ≤ 0.5625) :
    b+c+d ≤ 0.60005 ∧ b ≤ 0.205 ∧ c+d+q ≤ 0.99995 := by
  exact ⟨by linarith, by linarith, by linarith⟩

theorem lc_remaining (a b c d k q : ℝ)
    (ht : a+b+c+d+k = 1) (hcd : 0.3746 ≤ c+d)
    (hs : b+c+d ≤ q+0.0002) (hp : d+k ≤ q+0.0002)
    (hq : q ≤ 0.5625) :
    b ≤ 0.1881 ∧ 0.4373 ≤ a+k ∧ 0.4373 ≤ a+b+c := by
  exact ⟨by linarith, by linarith, by linarith⟩

#print axioms lc_free
#print axioms lc_largest
#print axioms lc_pair
#print axioms lc_top_two
#print axioms lc_triple
#print axioms lc_remaining

end GoldbachCollab.MajorBridge
end
