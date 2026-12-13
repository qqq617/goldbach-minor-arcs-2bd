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


theorem dm_lower (t b d u r a : ℝ) (hd : 0 < d) (hr : 0 < r)
    (hf : b-d*a ≤ t) (hi : u+r*a ≤ t) :
    (u*d+b*r)/(d+r) ≤ t := by
  rw [div_le_iff₀ (by positivity : 0 < d+r)]
  nlinarith [mul_le_mul_of_nonneg_right hf hr.le, mul_le_mul_of_nonneg_right hi hd.le]

theorem dm_intersect (t b d u r : ℝ) (hd : 0 < d) (hr : 0 < r) :
    (u*d+b*r)/(d+r) ≤ t ↔ (b-t)/d ≤ (t-u)/r := by
  rw [div_le_iff₀ (by positivity : 0 < d+r), div_le_div_iff₀ hd hr]
  constructor <;> intro h <;> linarith

theorem dm_pos (z v : ℝ) :
    max 0 z + max 0 (v-2*max 0 z)/2 = max (max 0 z) (v/2) := by
  rcases le_total 0 (v-2*max 0 z) with h|h
  · rw [max_eq_right h, max_eq_right (by linarith : max 0 z ≤ v/2)]
    ring
  · rw [max_eq_left h, max_eq_left (by linarith : v/2 ≤ max 0 z)]
    ring

theorem dm_mixed (s q f a : ℝ) :
    let h := 2*q+f-1
    let u := f-a
    let r := s+a-h
    let b := q+f+3*s/2-1
    b+(h+a+2*u+4*r-2*s)/6 = (5*f+11*s-3)/6 + a/2 ∧
      (h+a+5*u+10*r-5*s)/6 = (5*f-9*h+5*s)/6+a := by
  dsimp
  constructor <;> ring

theorem dm_v_floor (s f a : ℝ) (ha : 0 ≤ a) (hv : 3 ≤ 5*f+11*s) :
    0 ≤ (5*f+11*s-3)/6 + a/2 := by
  linarith
end GoldbachCollab.MajorBridge
end
