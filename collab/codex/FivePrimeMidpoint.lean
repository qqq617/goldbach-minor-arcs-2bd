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

/- Indices are multiplied by 10^6. The weight on e is taken on its entire
   original interval when the largest left prime is opened. -/
theorem fpm_parent (x y z w p e : ℝ)
    (hx : 142840 ≤ x) (ho : x ≤ y) (hw : 374600 ≤ w)
    (hy : y+w ≤ 563000) (hz : w-126000 ≤ z) (hs : x+y+z+w = 1000000)
    (hp : p ≤ 500000) (he : e ≤ 62500) (hq : 529000 ≤ p+e) :
    w ≤ 420160 ∧ y ≤ 188400 ∧ z ≤ 339720 ∧
    100000 ≤ p+e-w ∧ p+e-w+13980 ≤ x+e ∧ x+e ≤ 250900 ∧
    p+e+w ≤ 982660 ∧
    3*(x+e)+(p+e-w) ≤ 999800 ∧ (x+e)+(p+e-w) ≤ 499800 ∧
    4*(x+e)+p+e+w ≤ 1999800 ∧ 2*(x+e)+p+e+w ≤ 1499800 ∧
    w-139380+13380 ≤ z ∧ (418140 ≤ w → 292140 ≤ z) := by
  repeat' apply And.intro
  all_goals intros
  all_goals linarith

theorem fpm_split (x y r s w : ℝ)
    (hx : x ≤ y) (hw : 374600 ≤ w) (hy : y+w ≤ 563000)
    (hr : 139380 ≤ r) (ht : r+s = w) :
    x+y ≤ 423620 ∧ y+s ≤ 423620 ∧ (142840 ≤ x → w ≤ 423620) := by
  repeat' apply And.intro
  all_goals intros
  all_goals linarith

theorem fpm_middle (a b c d k q : ℝ)
    (hs : a+b+c+d+k = 1000000) (ha : 139380 ≤ a) (hb : a ≤ b)
    (hc : b ≤ c) (hd : c ≤ d) (hk : 274750 ≤ k)
    (hq : q ≤ 562500) (hu : c+d ≤ 423620) :
    b+c+d ≤ 585870 ∧ b ≤ 195290 ∧ c+d+q ≤ 986120 ∧
    (b+c+d ≤ q+200 → c+d ≤ q-138880) := by
  repeat' apply And.intro
  all_goals intros
  all_goals linarith

theorem fpm_first (a p e : ℝ) (hu : e ≤ 62500) (hp : p ≤ 500000)
    (hl : a ≤ 142840 → 2*p+e/2 ≤ 7*a+100)
    (hm : 142840 ≤ a → a ≤ 145820 → 1000000+4*p+e ≤ 21*a+100) :
    (a ≤ 142840 ∧ 4*p+e ≤ 14*a+200) ∨ 1000000+4*p+e ≤ 21*a+300 := by
  rcases le_total a 142840 with h|h
  · exact Or.inl ⟨h, by linarith [hl h]⟩
  right
  rcases le_total a 145820 with g|g
  · linarith [hm h g]
  · linarith

theorem fpm_marker (a b c d k n s : ℝ) (hs : a+b+c+d+k = 1000000)
    (ha : a ≤ b) (hb : b ≤ c) (hc : c ≤ d) (hk : 274750 ≤ k)
    (hn : n ≤ 502000)
    (hcse : (a+b+c ≤ d+k ∧ n = d+k ∧ s = d) ∨
            (d+k ≤ a+b+c ∧ n = a+b+c ∧ s = c)) :
    500000 ≤ n ∧ 166000 ≤ s ∧ s ≤ 227250 := by
  rcases hcse with ⟨h,g,u⟩|⟨h,g,u⟩
  all_goals repeat' apply And.intro
  all_goals linarith

theorem fpm_costs (s n p e f q h : ℝ)
    (hs : 166000 ≤ s) (ht : s ≤ 227250)
    (hn : 500000 ≤ n) (hn' : n ≤ 502000)
    (hp : p ≤ 500000) (he : e ≤ 62500) (hq : 529000 ≤ q)
    (hr : q = p+e) (hf : f = n-p) (hh : h = 2*q+f-1000000) :
    0 ≤ f ∧ f ≤ 35500 ∧ 58000 ≤ h ∧ h ≤ 129000 ∧
    2*f+h-s ≤ -1500 ∧ 4*q+5*f+2*s ≤ 2800000 ∧
    2*(q+f)+3*s ≤ 1900000 ∧ 2*h-q ≤ -270000 ∧
    12*q+13*f-7000000-2*s ≤ -100000 ∧
    3*(q+f) ≤ 1693500 ∧
    201*s+10*s-27*h ≤ 134*(999800-q-f) ∧
    201*s+20*s-67*h ≤ 134*(999800-q-f) := by
  repeat' apply And.intro
  all_goals linarith

theorem fpm_thin (A u v B L J : ℝ) (hu : 0 < u) (hB : 0 < B)
    (hL : 1 ≤ L) (hJ : 1 ≤ J) (hA : A ≤ L*u*v) (hv : v ≤ u)
    (hb : B*B ≤ A) (h : u ≤ B*J) :
    A ≤ L*(B*J)*(B*J) ∧ u*u ≤ A*J^2 := by
  have hz := mul_pos hB (by linarith : 0 < J)
  have hL' : 0 ≤ L := by linarith
  constructor
  · calc
      A ≤ L*u*v := hA
      _ ≤ L*u*(B*J) := mul_le_mul_of_nonneg_left (hv.trans h) (by positivity)
      _ ≤ L*(B*J)*(B*J) := by gcongr
  · calc
      u*u ≤ (B*J)*(B*J) := by gcongr
      _ = (B*B)*J^2 := by ring
      _ ≤ A*J^2 := by gcongr

end GoldbachCollab.MajorBridge
end
