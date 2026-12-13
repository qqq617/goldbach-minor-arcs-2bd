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


theorem sdb_large (s p r u y : ℝ) (hs : 0 ≤ s) (hp : 0 ≤ p)
    (hp8 : 8*p ≤ s) (hr : 3*p/2+r ≤ 3*s/4)
    (h0 : s/4-p/2 ≤ u) (h1 : u ≤ s) :
    let t := 3*p/2+s/4
    p+r-s ≤ t ∧ 2*p+s-y ≤ 2*s-y ∧ 3*p+r+u-y ≤ 2*s-y ∧
    s-3*u ≤ t ∧ 2*p+2*s-y-2*u ≤ 2*s-y ∧ p+r-2*u ≤ t ∧
    3*p+s+r-y-u ≤ 2*s-y ∧ 2*p+r-2*u ≤ t := by
  dsimp
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem sdb_overlap (s p r u : ℝ) (hs : 0 ≤ s) (hp : 0 ≤ p)
    (hr : 3*p/2+r ≤ 3*s/4) (h0 : u ≤ s/4-p/2) :
    2*p+r-s ≤ 3*p/2+s/4 ∧
     4*p+r+2*u-s-(1-7/32)*s ≤ 3*p/2+s/4 ∧
     2*p+u ≤ 3*p/2+s/4 ∧ 7/32*(2*p+s) ≤ 3*p/2+s/4 := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

theorem sdb_primitive (D k B U X Y I T : ℝ) (hB : B ≠ 0)
    (hu : U ≠ 0) (hx : X ≠ 0) (hy : Y ≠ 0) (h : B*U^2*I*T = X*Y) :
    D*k*I*T/(X*Y)=D*k/(B*U^2) := by
  field_simp
  linear_combination (D*k)*h

theorem sdb_ratio (S X b U o z d M : ℝ) (hx : 0 < X)
    (hb : 0 < b) (hu : 0 < U) (ho : 0 < o) (hz : 0 < z)
    (hd : 0 < d) (h : M = z*X*b*U*o/d) :
    z*S/M = d*S/(X*b*U*o) := by
  rw [h]
  field_simp

theorem sdb_z (d k b c z a u w : ℝ) (hd : d ≤ c) (hk : k ≤ b)
    (hz : z ≤ d+k-c) (hw : k ≤ w) :
    z-w+u ≤ u ∧ z-b+a ≤ a := by
  constructor <;> linarith
end GoldbachCollab.MajorBridge
end
