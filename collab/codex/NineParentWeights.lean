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

/- One unit is 10^(-6).  On each route r,s,t are the first three
   exponents in any order.  The designated label is r. -/
theorem nine_short_parent (r s t d k p : ℝ)
    (hr₀ : 144900 ≤ r) (hr₁ : r ≤ 155100)
    (hs₀ : 144900 ≤ s) (hs₁ : s ≤ 155100)
    (ht₀ : 144900 ≤ t) (ht₁ : t ≤ 155100)
    (hd₀ : 253700 ≤ d) (hd₁ : d ≤ 271200)
    (hk₀ : 286100 ≤ k) (hk₁ : k ≤ 301600)
    (hj : d+k ≤ 562800) (hv : s+t+d ≤ 562800) (hp : p ≤ 500000) :
    r < 250000 ∧ 250000 < d ∧ d < min k (s+t) ∧
    max k (s+t) < d+min k (s+t) ∧
    142840 < r ∧ d < 277400 ∧ max k (s+t) < 354600 ∧
    512000 < d+min k (s+t) ∧
    p+21100 < d+max k (s+t) ∧ d+max k (s+t) < 562900 := by
  rcases le_total k (s+t) with h|h
  · rw [min_eq_left h, max_eq_right h]
    repeat' apply And.intro
    all_goals linarith
  · rw [min_eq_right h, max_eq_left h]
    repeat' apply And.intro
    all_goals linarith

theorem nine_long_parent (r s t d k : ℝ)
    (hr₀ : 144900 ≤ r) (hr₁ : r ≤ 155100)
    (hs₀ : 144900 ≤ s) (hs₁ : s ≤ 155100)
    (hk : 286100 ≤ k) (hu : k ≤ 301600)
    (hl : 402900 ≤ t+d) (hw : t+d ≤ 417000)
    (hn : r+s+t+d+k = 1000000)
    (hi : r+t+d ≤ 562800) (hj : s+t+d ≤ 562800) :
    142840 < min r s ∧ max r s < 250000 ∧ 250000 < k ∧ k < t+d ∧
    t+d < s+k ∧ 374600 < t+d ∧ 512000 < min r s+(t+d) ∧
    max r s+(t+d) < 563000 ∧ 274750 < k ∧ t+d-126000 < k := by
  rcases le_total r s with h|h
  · rw [min_eq_left h, max_eq_right h]
    repeat' apply And.intro
    all_goals linarith
  · rw [min_eq_right h, max_eq_left h]
    repeat' apply And.intro
    all_goals linarith

theorem nine_no_other_pair (r s d k : ℝ) (hr : 144900 ≤ r)
    (hs : s ≤ 155100) (ho : r ≤ s) (hd : 253700 ≤ d)
    (hk : 286100 ≤ k) (hc : 402900 ≤ r+d) :
    r+s < 374600 ∧ 354600 < r+d ∧ 420160 < r+k ∧ 420160 < d+k := by
  repeat' apply And.intro
  all_goals linarith

theorem nine_restore_edges (a b c d k : ℝ) (ha : 143900 ≤ a)
    (hb : a ≤ b) (hc : b ≤ c) (h₁ : c ≤ 156100)
    (hd : 252900 ≤ d) (h₂ : d ≤ 272100)
    (hk : 285900 ≤ k) (h₃ : k ≤ 302100) :
    139380 < a ∧ c < d ∧ d < 277400 ∧ d < k ∧
    274750 < k ∧ k < 346640 ∧ 374600 < c+d ∧
    502000 < d+k ∧ 538800 ≤ d+k ∧ d+max k (b+c) ≤ 584300 := by
  have hu : max k (b+c) ≤ 312200 := max_le (by linarith) (by linarith)
  repeat' apply And.intro
  all_goals linarith

theorem nine_marked_pair (r s t d k : ℝ)
    (hr : 144900 ≤ r) (hs : 144900 ≤ s) (ht : 144900 ≤ t)
    (hd : 253700 ≤ d) (hk : 286100 ≤ k) :
    250000 < r+s ∧ 250000 < s+t ∧ 250000 < r+t ∧
    250000 < d ∧ 250000 < k ∧ 250000 < r+d := by
  repeat' apply And.intro
  all_goals linarith

theorem nine_log_weight (l a b c : ℝ) :
    2*(((l-a)+(l-b)+(l-c))+
       ((l-a)+(l-a)+(l-b)+(l-b)+(l-c)+(l-c))) =
    6*(3*l-(a+b+c)) := by ring

theorem nine_full_weight (g a b c : ℝ) :
    2*(g-(a+b+c)-(2*a+2*b+2*c)) = 2*g-6*(a+b+c) := by ring

#print axioms nine_short_parent
#print axioms nine_long_parent
#print axioms nine_no_other_pair
#print axioms nine_restore_edges
#print axioms nine_marked_pair
#print axioms nine_log_weight
#print axioms nine_full_weight

end GoldbachCollab.MajorBridge
end
