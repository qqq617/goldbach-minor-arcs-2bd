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


theorem ldm_scale (j t d s p : ℝ) (hp : 8*p ≤ s)
    (hj : j ≤ s) (ht : 3*s/2 ≤ t) (ht' : t ≤ 2*s)
    (hd : 2*d ≤ j+t-2*s) (hn : 0 ≤ d) :
    d ≤ s/2 ∧ 5*s/4 ≤ t-d ∧ 2*p+s ≤ t-d ∧ j+t-2*d-2*s ≤ s ∧
    (t-d)+(j-d) ≤ 3*s ∧ j+t-3*s ≤ 0 := by
  refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem ldm_pack (X Y S P L Z : ℝ) (hx : 0 < X) (hy : 0 < Y)
    (hs : 0 < S) (hp : 0 < P) (hz : 0 < Z) :
    let t := X*Y/S^2
    t/S*(L*S/X+S^2/Y)=L*Y/S^2+X/S ∧
    t/(Z*P)*(P*L*S/X)=L*Y/(Z*S) := by
  dsimp
  constructor <;> field_simp

theorem ldm_high (o : ℝ) (ho : 0 < o) :
    o*(1+o+1/o)=1+o+o^2 := by
  field_simp
  ring

theorem ldm_hecke (j m g : ℕ) (hg : g ∣ j) (hm : g ∣ m) :
    (j/g)*(m/g)*g^2=j*m := by
  rw [show (j/g)*(m/g)*g^2=(j/g*g)*(m/g*g) by ring,
      Nat.div_mul_cancel hg, Nat.div_mul_cancel hm]
end GoldbachCollab.MajorBridge
end
