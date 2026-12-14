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

/- All logarithmic sizes except in the weight inequalities and spectral
   identity are expressed in millionths. -/
theorem six_window_near (x s n p e q : ℝ)
    (hx : 139380 ≤ x) (hs : x ≤ s) (hm : 3*s ≤ n)
    (hl : 549500 ≤ q) (h : q = p+e) (he : e ≤ 62500)
    (hn : n ≤ 523500) (hd : n ≤ 520000 ∨ 3*n ≤ 1008000+q) :
    3*n-p+e-s ≤ 996120 ∧ s+e ≤ 237000 ∧
    192*(n+e)+288*(s+e)+7000000+128*(250000-s-e) ≤ 192*987000 ∧
    3*(n+e) ≤ 1758000 := by
  rcases hd with h₁|h₁ <;> (repeat' apply And.intro) <;> linarith

theorem six_window_chain (x y z t u w m q : ℝ)
    (hx : 139380 ≤ x) (hy : x ≤ y) (hz : y ≤ z)
    (ht : z ≤ t) (hu : t ≤ u) (hw : u ≤ w)
    (hs : x+y+z+t+u+w = 1000000)
    (hm : 520000 ≤ m) (hmq : 1008000+q ≤ 3*m)
    (hh : t+u+w ≤ q+200) (hq : q ≤ 562500)
    (h₁ : y+t+w ≤ 1000000-m ∨ m ≤ y+t+w)
    (h₂ : x+t+w ≤ 1000000-m ∨ m ≤ x+t+w)
    (h₃ : x+z+w ≤ 1000000-m ∨ m ≤ x+z+w)
    (h₄ : x+y+w ≤ 1000000-m ∨ m ≤ x+y+w) :
    m ≤ x+y+w ∧ z ≤ 160000 ∧ 145760 ≤ z ∧ u ≤ 188480 ∧ w ≤ 271180 := by
  have a : m ≤ y+t+w := by rcases h₁ with h|h <;> linarith
  have b : m ≤ x+t+w := by rcases h₂ with h|h <;> linarith
  have c : m ≤ x+z+w := by rcases h₃ with h|h <;> linarith
  have d : m ≤ x+y+w := by rcases h₄ with h|h <;> linarith
  repeat' apply And.intro
  all_goals linarith

theorem six_window_support (w q : ℝ)
    (hq : 549500 ≤ q) (hl : q-125200 ≤ 2*w) (hu : w ≤ 271180) :
    212150 ≤ w ∧ w+820 ≤ 272000 := by
  constructor <;> linarith

theorem six_window_weight (n a w : ℝ) (h₀ : 0 ≤ a) (ha : a ≤ n)
    (hw : 0 ≤ w) :
    12*|n-a| ≤ |-15*n| ∧ 12*|n-a| ≤ |-3*(4*n+w)| := by
  rw [abs_of_nonneg (show 0 ≤ n-a by linarith),
    abs_of_nonpos (show -15*n ≤ 0 by linarith),
    abs_of_nonpos (show -3*(4*n+w) ≤ 0 by linarith)]
  constructor <;> linarith

theorem six_window_delta (x y z t u w p e r : ℝ)
    (hs : x+y+z+t+u+w = 1) :
    2*(p+e+(x+y+w-(p+e)+r)/2+3*(x+2*r)/2) +
      ((z-x)+(t-x)+(u-x)+(1/2-p)+8*(1/16-e)+7*(e-r)) = 2 := by
  linarith

theorem six_window_strip (x y z t u p e r d : ℝ) (hy : x ≤ y)
    (hz : y ≤ z) (ht : z ≤ t) (hu : t ≤ u)
    (hp : p ≤ 1/2) (he : e ≤ 1/16) (hr : r ≤ e)
    (hd : (z-x)+(t-x)+(u-x)+(1/2-p)+8*(1/16-e)+7*(e-r) ≤ d) :
    u-x ≤ d ∧ 1/2-p ≤ d ∧ 8*(1/16-e) ≤ d ∧ 7*(e-r) ≤ d ∧
    7*(1/16-r) ≤ d := by
  repeat' apply And.intro
  all_goals linarith

theorem six_window_seven (a b c d e f s q : ℝ)
    (ha : 133600 ≤ a) (hb : a ≤ b) (hc : b ≤ c)
    (hd : c ≤ d) (he : d ≤ e) (hf : e ≤ f) (hs : f ≤ s)
    (ht : a+b+c+d+e+f+s = 1000000) (hq : q ≤ 562500) :
    133600 ≤ s ∧ s ≤ 198400 ∧
    ∃ v : ℝ, (v = a+b+c ∨ v = b+c+d ∨ v = c+d+e) ∧
        q+200 ≤ v+s ∧ v+s ≤ 599200 ∧ v+q ≤ 991600 := by
  refine ⟨by linarith, by linarith, ?_⟩
  rcases le_total (q+200) (a+b+c+s) with h|h
  · exact ⟨a+b+c, Or.inl rfl, h, by linarith, by linarith⟩
  rcases le_total (q+200) (b+c+d+s) with g|g
  · exact ⟨b+c+d, Or.inr (Or.inl rfl), g, by linarith, by linarith⟩
  exact ⟨c+d+e, Or.inr (Or.inr rfl), by linarith, by linarith, by linarith⟩

theorem six_window_nosplit (x y : ℝ)
    (hx : 139380 ≤ x) (hy : 139380 ≤ y) :
    277400 < x+y ∧ 250000 < x+y := by
  constructor <;> linarith

#print axioms six_window_near
#print axioms six_window_chain
#print axioms six_window_support
#print axioms six_window_weight
#print axioms six_window_delta
#print axioms six_window_strip
#print axioms six_window_seven
#print axioms six_window_nosplit

end GoldbachCollab.MajorBridge
end
