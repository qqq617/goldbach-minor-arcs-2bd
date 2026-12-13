import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Int.ModEq
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge

/-! The two common factors, dual lengths, and selection in the four-prime sum. -/

set_option maxHeartbeats 1900000
variable {q x y z w p e b t : ℝ}

theorem free_slot_cross (a g u u' i i' h h' : ℤ) :
    h*(g*u')*(a*i')-h'*(g*u)*(a*i) =
      a*g*(h*(u'*i')-h'*(u*i)) := by ring

theorem free_slot_reduction (a g u u' i i' D r r' f f' : ℤ)
    (h : D*(g*u)*r = 1+a*i*f) (h' : D*(g*u')*r' = 1+a*i'*f') :
    D*(g*u*u')*(i'*r-i*r')-(u'*i'-u*i) =
      (a*i*i')*(u'*f-u*f') := by
  linear_combination i'*u'*h-i*u*h'

theorem free_slot_lengths {c d r s j m v g A l : ℝ}
    (hc : c+r=q) (hd : d+s+w=1) (ht : t=s+r)
    (hm : m=A+g) (hv : v=2*r-A) (hj : j=c+v-d) (hl : l=2*s-g) :
    let H := q-w
    let S := t-m
    j=g+S+(q+w-1) ∧ l+v=m+2*S ∧
      1+(S+H)+j=l+2*(c+v) ∧
      2*t-m+d+l/2+j/2+H-(d+c+2*t)=(3*t+H-1)/2-3*m/2 ∧
      (q+w-1)+(t-H)=t+2*w-1 := by
  dsimp only
  repeat' apply And.intro
  all_goals linarith

theorem free_slot_zero {r A g : ℝ} (ha : A ≤ r) (hg : 0 ≤ g)
    (hq : 0.529 ≤ q) (hh : q-w < t) (ht : 3*t+q-w < 1) :
    2*(q-w)+2*A-(A+g)-(q-r)-2*r ≤ 2*(q-w)-q ∧
      2*(q-w)-q < -0.029 := by
  constructor <;> linarith

theorem free_slot_inverse {m r v d a l h : ℝ}
    (hm : 0 ≤ m) (hr : 0 ≤ r) (hv : 0 ≤ v) (hd : 0 ≤ d)
    (ha : 0 ≤ a) (hl : l ≤ 0) (hh : h ≤ 0) :
    let X := l+r+v+(r-m)-d
    let J := h+r+v+l-a-d
    (-2*(7/64)*l-d-r-2*v+min 0 X ≤ 0) ∧
    -2*(7/64)*l-d-r-2*v+min 0 X+J ≤ 0 ∧
    (1-2*(7/64))*l-d-v+max 0 J ≤ max 0 (h+r) := by
  dsimp only
  have hu := min_le_left (0:ℝ) (l+r+v+(r-m)-d)
  have hx := min_le_right (0:ℝ) (l+r+v+(r-m)-d)
  have h₁ := le_max_left (0:ℝ) (h+r)
  have h₂ := le_max_right (0:ℝ) (h+r)
  refine ⟨by linarith, by linarith, ?_⟩
  rcases max_choice (0:ℝ) (h+r+v+l-a-d) with h'|h' <;> rw [h'] <;> linarith

def freeSlotRange (q w b : ℝ) : Prop :=
  0.529 ≤ q ∧ q ≤ 0.5625 ∧ 0.10 ≤ q-w ∧ q-w+0.0002 ≤ b ∧
    b ≤ 0.30 ∧ q+w < 1 ∧
    (3*b+(q-w)-1)/2+max 0 (0.25-b)+max 0 (b+2*w-1)/2 ≤ -0.0001

theorem free_slot_range (hq : 0.529 ≤ q) (hQ : q ≤ 0.5625)
    (h : 0.10 ≤ q-w) (hh : q-w+0.0002 ≤ b)
    (hb : b ≤ 0.30) (hw : q+w < 1)
    (h₁ : 3*b+q-w ≤ 0.9998)
    (h₃ : 4*b+q+w ≤ 1.9998) (h₄ : 2*b+q+w ≤ 1.4998) :
    freeSlotRange q w b := by
  refine ⟨hq,hQ,h,hh,hb,hw,?_⟩
  rcases max_choice (0:ℝ) (0.25-b) with hi|hi <;> rw [hi] <;>
    rcases max_choice (0:ℝ) (b+2*w-1) with hj|hj <;> rw [hj] <;> linarith

def freeFour (x y z w q p e : ℝ) : Prop :=
  0.13938 ≤ x ∧ x ≤ y ∧ y ≤ z ∧ z ≤ 0.265 ∧ x+y+z+w=1 ∧ 0.3442 ≤ w ∧
  q=p+e ∧ p ≤ 0.5 ∧ e ≤ 0.0625 ∧ 0.529 ≤ q ∧ q ≤ 0.5625 ∧
  x+w ≤ q+0.00021 ∧ y+z ≤ q+0.00021 ∧ y+w ≤ 0.60 ∧ (w ≤ 0.365 ∨ y+w ≤ q+0.0005)

theorem free_slot_upper (hs : freeFour x y z w q p e) :
    w ≤ 0.391 ∧ w < 3*0.1336 ∧ w-0.13937 ≤ 0.252 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,hh⟩ := hs
  rcases hh with h|h
  all_goals repeat' apply And.intro
  all_goals linarith

theorem free_slot_outer (hs : freeFour x y z w q p e) (hw : w ≤ 0.365)
    (hz : 3*z+q-w ≤ 0.9997) : freeSlotRange q w z := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := hs
  apply free_slot_range <;> linarith

theorem free_slot_next (hs : freeFour x y z w q p e) (hw : w ≤ 0.365)
    (hz : 0.9997 ≤ 3*z+q-w) (hy : q+0.0005 ≤ y+w) :
    freeSlotRange q w y := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := hs
  apply free_slot_range <;> linarith

theorem free_slot_joint (hs : freeFour x y z w q p e) (hy : y+w ≤ q+0.0005)
    (hz : 0.365 ≤ w ∨ 0.9997 ≤ 3*z+q-w) : freeSlotRange q w (x+e) := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := hs
  apply free_slot_range
  all_goals rcases hz with h|h <;> linarith

theorem free_slot_covered (hs : freeFour x y z w q p e) :
    freeSlotRange q w z ∨ freeSlotRange q w y ∨ freeSlotRange q w (x+e) := by
  by_cases hw : w ≤ 0.365
  · rcases le_total (3*z+q-w) 0.9997 with hz|hz
    · exact Or.inl (free_slot_outer hs hw hz)
    · rcases le_total (q+0.0005) (y+w) with hy|hy
      · exact Or.inr (Or.inl (free_slot_next hs hw hz hy))
      · exact Or.inr (Or.inr (free_slot_joint hs hy (Or.inr hz)))
  · have hs' := hs
    obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,h⟩ := hs'
    exact Or.inr (Or.inr (free_slot_joint hs (h.resolve_left hw) (Or.inl (le_of_not_ge hw))))

end GoldbachCollab.MajorBridge
end
