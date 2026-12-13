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


theorem dds_rows (P R S T e : ℝ) (hp : 0 < P) (hr : 0 < R)
    (hs : 0 < S) (he : 0 < e) :
    let M := S*R*e
    S/(P^2*M^2)*(T*P^2*R)=T/(M*e) ∧
      S/M^2*(T*P^2*R)=T/((M/P^2)*e) := by
  dsimp
  constructor <;> field_simp

theorem dds_short (p r e t : ℝ) (hp : 0 ≤ p) :
    25/32*t+min (2*p+r) (2*p-r-e-t) ≤ 2*p-9/16*r-25/32*e ∧
    25/32*t+min r (2*p-r-e-t) ≤ 2*p-9/16*r-25/32*e := by
  have ha := min_le_left (2*p+r) (2*p-r-e-t)
  have hb := min_le_right (2*p+r) (2*p-r-e-t)
  have hc := min_le_left r (2*p-r-e-t)
  have hd := min_le_right r (2*p-r-e-t)
  constructor <;> linarith

theorem dds_cut (p h s r v : ℝ) (hr : r=p+s-h)
    (hp : 3*p ≤ h) (hv : s-r ≤ v) : p+h-2*v ≤ 0 := by
  linarith

theorem dds_long (s r p f e t : ℝ)
    (ht : t ≤ s+r+e) (hf : f+3*p/2+r ≤ 3*s/4) :
    min e f+3*p/2+t-7*s/4-e ≤ 0 ∧ min e f-e ≤ 0 := by
  have h₁ := min_le_left e f
  have h₂ := min_le_right e f
  constructor <;> linarith

theorem dds_shift (f a s h x : ℝ) :
    (f-a-x)+3*a/2+(s+a-h+x)-3*s/4 =
       3*a/2+s/4-(h-f) := by
  ring
end GoldbachCollab.MajorBridge
end
