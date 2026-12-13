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


theorem rd_dilation (q f s a x : ℝ)
    (h0 : 0 ≤ x) (h1 : x ≤ a)
    (hf : 2*a < f) (hp : 0 < a) (h4 : 4*a < 2*q+f-1)
    (hr : 7*s/25+a < 2*q+f-1) (hu : 2*q+f-1+a < s)
    (hb : 23*a < 9*(s-(2*q+f-1))) (hc : 3*a/2+s/4 < 2*q-1) :
    let F := f-a-x
    let H := 2*q+f-1-x
    let R := s+a-H
    0 < F ∧ 3*a < H ∧ H+a < s ∧ 7/32*(s+H) < H ∧
      2*a < 9/16*R ∧ F+3*a/2+R < 3*s/4 ∧ 7/32*(s+H+a) < H+a := by
  dsimp
  refine ⟨?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem rd_early (q f s a x : ℝ) :
    let h := 2*q+f-1
    let F := f-a-x
    let H := h+a-x
    let C := q+f-x
    2*F+H-s=2*f+h-s-a-3*x ∧
    F+2*H-C=2*h+a-q-2*x ∧
    2*F+2*H-C+1/4+F/4-s/2 =
      5*f/4+2*h-q+1/4-s/2-a/4-13*x/4 := by
  dsimp
  refine ⟨?_,?_,?_⟩ <;> ring

theorem rd_late (q f s a x : ℝ) (hx : 0 ≤ x)
    (h1 : q+f+3*s/2 < 1) (h2 : 4*q+5*f+2*s-3 < a) :
    let F := f-a-x
    let H := 2*q+f-1+a-x
    let C := q+f-x
    F+3*s/2+H-C+max 0 ((1+F)/4-s) < 0 := by
  dsimp
  rcases le_total 0 ((1+(f-a-x))/4-s) with h|h
  · rw [max_eq_right h]
    linarith
  · rw [max_eq_left h]
    linarith

theorem rd_band (m q s f a h : ℝ) (hm : 0 < m) (ha : m ≤ a)
    (hU : 5*f+8*h-4*q+1-2*s+4*m ≤ a) (hB : 4*q+5*f+2*s-3+4*m ≤ a)
    (h4 : 4*a+m ≤ h) (h7 : 7*s/25+a+m ≤ h)
    (h9 : 23*a+16*m ≤ 9*(s-h)) :
    3*a-h ≤ -m ∧ h+a-s ≤ -m ∧ 7/32*(s+h)-h ≤ -m ∧
    5*f/4+2*h-q+1/4-s/2-a/4 ≤ -m ∧
    q+f+3*s/2-1+(1+f-a)/4-s ≤ -m ∧ 2*a-9/16*(s+a-h) ≤ -m := by
  refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> linarith
end GoldbachCollab.MajorBridge
end
