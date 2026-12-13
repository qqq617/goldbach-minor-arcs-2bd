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


theorem dcd_twist (m n h : ℕ) (lo : 2 ≤ m) (f : n ≤ max m 2)
    (back : m ≤ max n 2) (deg : h ≤ 2 - min n 2) :
    h+n ≤ m ∧ m ≤ h+n+2 ∧ (2 < m → n=m) := by
  omega

theorem dcd_short (s p z c t y : ℝ)
    (hz : -2*p ≤ z) (hy : c ≤ t+z+y) :
    (7/32-1)*c-7/32*y+s+c-t-z ≤
      7/32*s+25/32*(s-t)+2*(25/32)*p := by
  linarith

theorem dcd_cancel (z c β t : ℝ) (hc : 0 ≤ c) (hb : β ≤ 0) :
    (7/32-1)*c + (z-c+β) -7/32*β + (t+c-z) ≤ t := by
  linarith

theorem dcd_layer (s p : ℝ) (hp : 0 ≤ p) (hu : 8*p ≤ s) :
    7/32*s+2*(25/32)*p ≤ 3*p/2+s/4 ∧ 2*p ≤ 3*p/2+s/4 := by
  constructor <;> linarith

theorem dcd_pole (S V X Y Q b : ℝ)
    (hS : 0 < S) (hV : 0 < V) (hX : 0 < X)
    (hY : 0 < Y) (hQ : 0 < Q) (hb : 0 < b) :
    Y/((Q/b^2)*V^2)=b^2*S/(X*(Q*V^2*S/(X*Y))) := by
  field_simp
end GoldbachCollab.MajorBridge
end
