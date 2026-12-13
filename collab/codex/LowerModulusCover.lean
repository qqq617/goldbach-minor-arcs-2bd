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

/- All coordinates are scaled by 10^6. The same predicates are used for
   the original four positions and for the pair replacing the largest one. -/
def lcMark (s f q : ℝ) : Prop :=
  150 ≤ f ∧ 3*f+2*q-s ≤ 999800 ∧ 4*q+5*f+2*s ≤ 2999200 ∧
  201*s ≤ 134*(999800-q-f) ∧
  201*s+10*s-27*(2*q+f-1000000) ≤ 134*(999800-q-f) ∧
  201*s+20*s-67*(2*q+f-1000000) ≤ 134*(999800-q-f)

def lcWindow (n b t q : ℝ) : Prop :=
  n+q ≤ 999800 ∧ q+150 ≤ b+t ∧ 2*b+t ≤ 999800 ∧ 2*b+2*t+q ≤ 1999800

def lcW398 (n b t q : ℝ) : Prop :=
  lcWindow n b t q ∧ b+q ≤ 995000 ∧ t ≤ 250000

def lcW307 (n b t q : ℝ) : Prop :=
  lcWindow n b t q ∧
  7000000 ≤ 96*(1999800-b-q-4*t) ∧ 21000000 ≤ 96*(3*(1999800-b-q)-8*t-1000000)

def lcW389 (n b t q : ℝ) : Prop :=
  lcWindow n b t q ∧ 2000000 ≤ t+2*b+2*q ∧ 2*t ≤ 3*(q-b) ∧
  4*t+b+q ≤ 1999800 ∧ 2*t+b+q ≤ 1499800 ∧
  62*t ≤ 17*999800 ∧ 28*t ≤ 17*499800

def lcStart (x y p e j : ℝ) : Prop :=
  y+e ≤ 300000 ∧ 4*(y+e)+e+2*p ≤ x+1999500 ∧ 2*(y+e)+e+2*p ≤ x+1499500 ∧
  j+800 ≤ y ∧ 3*(y+e)+e+j ≤ 999200 ∧ y+2*e+j ≤ 499200 ∧ 3*(j+600) ≤ p

def lcBase (x y z w p e q j : ℝ) : Prop :=
  139380 ≤ x ∧ x ≤ 142840 ∧ x ≤ y ∧ y ≤ z ∧ z ≤ w ∧
  y ≤ 277400 ∧ y+w ≤ 600000 ∧ x+y+z+w = 1000000 ∧
  x+w ≤ q+210 ∧ y+z ≤ q+210 ∧ q = p+e ∧ 534750 ≤ q ∧ q ≤ 562500 ∧
  p ≤ 500000 ∧ e ≤ 62500 ∧ 466500 ≤ p ∧ 4*p+e ≤ 14*x+200 ∧ x ≤ j+800 ∧ 2*j ≤ p

set_option maxRecDepth 6000 in
set_option maxHeartbeats 12000000 in
theorem lc_upper_pair (x y z w p e q j : ℝ)
    (h : lcBase x y z w p e q j) (hw : w ≤ 374600) (hp : 512000 ≤ x+w) :
    lcW398 w w (j+e) q ∨ lcW307 w w j q := by
  unfold lcBase at h
  rcases h with ⟨h0,h1,h2,h3,h4,h5,h6,h7,h8,h9,h10,h11,h12,h13,h14,h15,h16,h17,h18⟩
  rcases le_total (q+150) (w+j) with c0|c0
  · right; unfold lcW307 lcWindow
    repeat' apply And.intro
    all_goals linarith
  · left; unfold lcW398 lcWindow
    repeat' apply And.intro
    all_goals linarith

set_option maxRecDepth 6000 in
set_option maxHeartbeats 12000000 in
theorem lc_middle_pair (x y z w p e q j : ℝ)
    (h : lcBase x y z w p e q j) (hw : w ≤ 374600) (hp : 512000 ≤ y+z) :
    lcMark y (y+z-p) q ∨ lcW398 z (z+e) j q ∨ lcW389 w w (j+e) q ∨
    lcMark y (y+w-q) q ∨ lcW398 (x+y) (x+y) j q ∨ lcW398 (x+y) (x+y+e) j q ∨
    lcW398 (x+y) (x+y) (j+e) q ∨ lcStart x y p e j ∨ lcW389 (x+y) (x+y) (p-j) q := by
  unfold lcBase at h
  rcases h with ⟨h0,h1,h2,h3,h4,h5,h6,h7,h8,h9,h10,h11,h12,h13,h14,h15,h16,h17,h18⟩
  rcases le_total (q+150) (y+w) with c0|c0
  · rcases le_total (3*(y+w)-q-y) (999800) with c1|c1
    · right; right; right; left; unfold lcMark
      repeat' apply And.intro
      all_goals linarith
    · left; unfold lcMark
      repeat' apply And.intro
      all_goals linarith
  · rcases le_total (2*y+3*z-p+2*e) (999800) with c1|c1
    · left; unfold lcMark
      repeat' apply And.intro
      all_goals linarith
    · rcases le_total (2*(x+y)+j) (999800) with c2|c2
      · rcases le_total (q+150) (x+y+j) with c3|c3
        · right; right; right; right; left; unfold lcW398 lcWindow
          repeat' apply And.intro
          all_goals linarith
        · rcases le_total (2*(x+y+e)+j) (999800) with c4|c4
          · rcases le_total (p+150) (x+y+j) with c5|c5
            · right; right; right; right; right; left; unfold lcW398 lcWindow
              repeat' apply And.intro
              all_goals linarith
            · rcases le_total (p+150) (z+j) with c6|c6
              · right; left; unfold lcW398 lcWindow
                repeat' apply And.intro
                all_goals linarith
              · right; right; right; right; right; right; right; left; unfold lcStart
                repeat' apply And.intro
                all_goals linarith
          · rcases le_total (j+e) (250000) with c5|c5
            · right; right; right; right; right; right; left; unfold lcW398 lcWindow
              repeat' apply And.intro
              all_goals linarith
            · rcases le_total (2*(z+e)+j) (999800) with c6|c6
              · right; left; unfold lcW398 lcWindow
                repeat' apply And.intro
                all_goals linarith
              · rcases le_total (62*(p-j)) (17*999800) with c7|c7
                · right; right; right; right; right; right; right; right; unfold lcW389 lcWindow
                  repeat' apply And.intro
                  all_goals linarith
                · right; right; left; unfold lcW389 lcWindow
                  repeat' apply And.intro
                  all_goals linarith
      · right; left; unfold lcW398 lcWindow
        repeat' apply And.intro
        all_goals linarith

set_option maxRecDepth 6000 in
set_option maxHeartbeats 12000000 in
theorem lc_five_slots (x y z w p e q j a b : ℝ)
    (h : lcBase x y z w p e q j) (hw : 374600 ≤ w) (hp : y+w ≤ q+500)
    (hab : a ≤ b) (habw : a+b=w)
    (hz : z+b ≤ q+200) :
    lcW398 (a+b) (a+b) (j+e) q ∨ lcW398 (a+b) (a+b) j q ∨
    lcMark b (z+b-p) q ∨ lcW398 z (z+e) j q ∨
    lcW398 (x+b) (x+b) (j+e) q ∨ lcW307 (x+y) (x+y+e) j q := by
  unfold lcBase at h
  rcases h with ⟨h0,h1,h2,h3,h4,h5,h6,h7,h8,h9,h10,h11,h12,h13,h14,h15,h16,h17,h18⟩
  rcases le_total (p+150) (x+y+j) with c0|c0
  · right; right; right; right; right; unfold lcW307 lcWindow
    repeat' apply And.intro
    all_goals linarith
  · rcases le_total (2*b+3*z-p+2*e) (999800) with c1|c1
    · right; right; left; unfold lcMark
      repeat' apply And.intro
      all_goals linarith
    · rcases le_total (2*w+j) (999800) with c2|c2
      · rcases le_total (q+150) (w+j) with c3|c3
        · right; left; unfold lcW398 lcWindow
          repeat' apply And.intro
          all_goals linarith
        · rcases le_total (2*w+j+e) (999800) with c4|c4
          · left; unfold lcW398 lcWindow
            repeat' apply And.intro
            all_goals linarith
          · right; right; right; right; left; unfold lcW398 lcWindow
            repeat' apply And.intro
            all_goals linarith
      · right; right; right; left; unfold lcW398 lcWindow
        repeat' apply And.intro
        all_goals linarith

theorem lc_initial (x p e : ℝ) (hx : 139380 ≤ x) (hx' : x ≤ 142840)
    (hp : 472250 ≤ p) (hp' : p ≤ 500000) (he : e ≤ 62500) :
    x+e ≤ 250000 ∧ 3*(x-200) ≤ p ∧ 2*(x+e)+e+2*p ≤ 1499800 ∧
    x-200 ≤ 499800-x-2*e ∧ 70000 ≤ x-200 := by
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem lc_no_start (x y p e j h : ℝ) (lo : h-500 ≤ j)
    (upper : lcStart x y p e j → j+600 ≤ h) : ¬lcStart x y p e j := by
  intro hs
  linarith [upper hs]

#print axioms lc_initial
#print axioms lc_no_start
#print axioms lc_upper_pair
#print axioms lc_middle_pair
#print axioms lc_five_slots

end GoldbachCollab.MajorBridge
end
