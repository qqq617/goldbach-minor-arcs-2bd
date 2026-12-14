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


theorem pprb_shadow (s t B v : ℝ) (hs : 0<s) :
    (B/s)^2*v*s^4*t = B^2*v*s^2*t := by field_simp

theorem pprb_spike (m h B : ℝ) (hm : 0≤m) (hh : 0≤h) (hb : m*h≤B) :
    (m*h)^4 ≤ B^2*(m*h)^2 := by
  have hx := mul_nonneg hm hh
  have h2 : (m*h)^2 ≤ B^2 := by nlinarith
  calc
    (m*h)^4 = (m*h)^2*(m*h)^2 := by ring
    _ ≤ B^2*(m*h)^2 := mul_le_mul_of_nonneg_right h2 (sq_nonneg _)

theorem pprb_same (m h : ℝ) (hh : 0≤h) (hm : h≤m) :
    m*h^3 ≤ (m*h)^2 := by
  have hn : 0≤m := hh.trans hm
  have : 0 ≤ m*h^2*(m-h) := by
    have hmh := sub_nonneg.mpr hm
    positivity
  linarith

theorem pprb_mixture (r i : ℝ) :
    (r^2+i^2)^2 ≤ 2*(r^4+i^4) := by nlinarith [sq_nonneg (r^2-i^2)]

theorem pprb_absorb (p d e b : ℝ)
    (h : p+d ≤ 2*e+86*b) (he : 2*e ≤ d/2+b)
    (hp : 0≤p) (hd : 0≤d) :
    p≤87*b ∧ d≤174*b := by constructor <;> linarith

theorem pprb_ratio (C D V : ℝ) :
    C^2*V+C/D*(D^2*V) = (C^2+C*D)*V := by field_simp

theorem pprb_pair (m c d v : ℝ) (hd : c*d*v=m) :
    (c^2+c*d)*v = c^2*v+m := by linear_combination hd

theorem pprb_double (x y t z : ℝ) (ht : |t| ≤ 1/2)
    (hy : 0 ≤ y) (hd : x+y ≤ |t| * y+z) : x+y/2≤z := by
  linarith [mul_le_mul_of_nonneg_right ht hy]

end GoldbachCollab.MajorBridge
end
