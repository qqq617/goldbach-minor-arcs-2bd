import BalancedCore
import FiveMiddle

noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge

/-! Endpoints for the two sieve cutoffs and the five-prime correction. -/

set_option maxHeartbeats 2200000
variable {x y z w p e q r s t : ℝ}

theorem balanced_sieve_short (hb : balancedCore x y z w p e q)
    (ht : t ≤ 0.16725) :
    t+e-x ≤ -0.00024 ∧ 0.12521 ≤ x+q+p-t-1 ∧ x+q-1 < -0.207 ∧
    -0.5+x+t+e ≤ -0.04024 ∧
    (0.07 ≤ t → -0.5+2*x-t+e ≤ -0.04748) := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := hb
  repeat' apply And.intro
  all_goals intros
  all_goals linarith

theorem balanced_free_lengths (hb : balancedCore x y z w p e q)
    (hl : 0.16725 ≤ t) (hu : t ≤ 0.1904)
    (hr : 0 ≤ r) (hr' : r ≤ 0.006) :
    0.30959 ≤ p-t ∧ p-t ≤ 0.33275 ∧
    0.05649 ≤ e-r ∧ e-r ≤ 0.0625 ∧
    0.25245 ≤ q-w ∧ q-w ≤ 0.25253 ∧
    2*0.1336 < w ∧ w < 3*0.1336 ∧ z < 2*0.1336 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := hb
  repeat' apply And.intro
  all_goals linarith

theorem balanced_correction_bounds (hb : balancedCore x y z w p e q)
    (hr : 0.1336 ≤ r) (hrs : r ≤ s) (hw : r+s=w) :
    0.59358 ≤ x+y+r ∧ 2*(x+y+r) ≤ 1+y ∧
    y+0.0005 < 2*(x+y+r+q-1) ∧
    5*(x+y+r)+167*y/32-q < 3.714 ∧
    3*(x+y+r)+(167/32+22/17)*y-3*q < 1.657 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := hb
  repeat' apply And.intro
  all_goals linarith

theorem balanced_correction_choice (hb : balancedCore x y z w p e q)
    (hr : 0.1336 ≤ r) (hrs : r ≤ s) (hw : r+s=w) :
    fiveChoice (x+y+r) q y := by
  apply five_large_ok
  unfold fiveLarge
  obtain ⟨_,_,_,_,_⟩ := balanced_correction_bounds hb hr hrs hw
  obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := hb
  repeat' apply And.intro
  all_goals linarith

theorem balanced_dispersion_gaps (hb : balancedCore x y z w p e q) :
    0.0148 ≤ 3*(x+w-p)+2*q-x-1 ∧
    ∀ b : ℝ, q-w < b → 1.0098 < 3*b+q-w := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := hb
  constructor
  · linarith
  · intro b h
    linarith

theorem balanced_cut_difference (f : ℕ → ℤ) (I : Finset ℕ) (a b : ℕ)
    (hab : a ≤ b) :
    (∑ n ∈ I, if n ≤ b then f n else 0) -
        (∑ n ∈ I, if n ≤ a then f n else 0) =
      ∑ n ∈ I, if a < n ∧ n ≤ b then f n else 0 := by
  rw [← sum_sub_distrib]
  apply sum_congr rfl
  intro n _
  by_cases h : n ≤ a
  · simp [h, h.trans hab, not_lt.mpr h]
  · simp [h, lt_of_not_ge h]

end GoldbachCollab.MajorBridge
end
