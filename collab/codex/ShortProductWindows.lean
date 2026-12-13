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

/-! Exact affine choices in 418. -/

theorem spw_pair (x y z w q : ℝ) (hs : x+y+z+w = 1)
    (hy : y ≤ z) (hx : 0.13938 ≤ x) (hu : y ≤ 0.2774)
    (hq : 0.529 ≤ q) (hw : y+w ≤ 0.60) :
    y+w+1.5*y ≤ 0.99932 ∧ q+1.25*(y+w-q)+y/2 ≤ 0.74806 := by
  constructor <;> linarith

theorem spw_large_y (x y z w q : ℝ) (hs : x+y+z+w = 1)
    (hy : y ≤ z) (hb : 0.26 ≤ y) (hr : 1.99969 ≤ 6*x+2*q+7/96) :
    3*(y+w-q)+2*q-y ≤ 37373/37500 := by linarith

theorem spw_second (x y z w : ℝ) (hs : x+y+z+w = 1)
    (hy : y ≤ z) (hb : 0.245 ≤ y)
    (hv : 0.512 ≤ max (x+w) (y+z)) : 0.512 ≤ y+z := by
  rcases le_max_iff.mp hv with hm | hm
  · linarith
  exact hm

theorem spw_substitute (x y z w q p : ℝ)
    (hs : x+y+z+w = 1) (hy : y ≤ z)
    (hr : 1.99969 ≤ 6*x+2*q+7/96) (hq : 0.529 ≤ q) (he : q-p ≤ 0.0625)
    (hd : 0.9998 ≤ 3*(y+w)-q-y) :
    3*(y+z-p)+2*q-y < 0.955 ∧ q+(y+z-p)+1.5*y < 0.970 ∧
    q+1.25*(y+z-p)+y/2 < 0.724 := by
  refine ⟨?_, ?_, ?_⟩ <;> linarith

theorem spw_gap (x y p : ℝ) (hp : p ≤ 0.5)
    (hl : max (min x (p/3) - 0.0005) (1-2*(x+y)) < 2.5*y+p-1) :
    0.26 ≤ y := by
  obtain ⟨ha,hb⟩ := max_lt_iff.mp hl
  rcases min_choice x (p/3) with h | h <;> rw [h] at ha <;> linarith

theorem spw_location (p q v : ℝ) (hv : 0.512 ≤ v)
    (hp : p ≤ 0.50) (ht : v ≤ q+0.00021) :
    0 < v-p-0.0047 ∧ v-p-0.0003 < q-p ∧
    v-p-0.0003 - (v-p-0.0047) = 0.0044 := by
  refine ⟨?_, ?_, ?_⟩ <;> linarith

theorem spw_window (s f q : ℝ) (hs : 0.13938 ≤ s)
    (hu : s ≤ 0.2774) (hq : q ≤ 0.5625) (hf : f ≤ 0.0047) :
    3*f+2*q-s ≤ 0.99972 ∧ q+f+1.5*s ≤ 0.9833 ∧
    q+1.25*f+s/2 ≤ 0.707075 := by
  refine ⟨?_, ?_, ?_⟩ <;> linarith

theorem spw_split (s h q f : ℝ) (hh : h = 2*q+f-1) :
    (q+f+1.5*s+max 0 (max ((10*s-27*h)/134) ((20*s-67*h)/134)) ≤ 0.9998) ↔
    (134*f ≤ 134*(0.9998-q)-201*s ∧
     107*f ≤ 134*(0.9998-q)-211*s+27*(2*q-1) ∧
     67*f ≤ 134*(0.9998-q)-221*s+67*(2*q-1)) := by
  rw [← le_sub_iff_add_le', max_le_iff, max_le_iff]
  constructor
  · rintro ⟨u,v,w⟩
    refine ⟨?_, ?_, ?_⟩ <;> linarith
  · rintro ⟨u,v,w⟩
    refine ⟨?_, ?_, ?_⟩ <;> linarith

theorem spw_complement (a b e : ℝ) (ha : a ≤ b) (hb : b ≤ e-a) :
    a ≤ min b (e-b) ∧ 2*min b (e-b) ≤ e := by
  constructor
  · exact le_min ha (by linarith)
  · linarith [min_le_left b (e-b), min_le_right b (e-b)]

theorem spw_prefix (a b c e : ℝ) (he : 3*a ≤ e)
    (hb : b < a) (hc : c < a) (ht : a ≤ b+c) :
    a ≤ min (b+c) (e-(b+c)) ∧ 2*min (b+c) (e-(b+c)) ≤ e :=
  spw_complement a (b+c) e ht (by linarith)

end GoldbachCollab.MajorBridge
end
