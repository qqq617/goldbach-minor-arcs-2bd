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


theorem sls_factor (p e d y a v : ℝ) (hv : v=p-d) :
    y+a+v-(p+e)=y+a-d-e := by linarith

theorem sls_old_window (y f q : ℝ)
    (hy : 25995/100000 ≤ y) (hy' : y ≤ 26705/100000)
    (hf : 0<f) (hf' : f ≤ 635/100000)
    (hq : 5624/10000 ≤ q) (hq' : q ≤ 5625/10000) :
    2*f+(2*q+f-1)-y ≤ -(1:ℝ)/10 ∧
    q+5/4*f+y/2 ≤ (71:ℝ)/100 ∧
    q+f+3/2*y ≤ (97:ℝ)/100 ∧
    10*y < 27*(2*q+f-1) ∧ 20*y < 67*(2*q+f-1) ∧
    1/4+f/4 < y := by
  refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem sls_new_window (y q v a : ℝ)
    (hy' : y ≤ 26705/100000)
    (hv : 2939/10000 ≤ v) (ha : a ≤ 59/10000)
    (hbound : y+2*a+2*v ≤ 87145/100000)
    (hq : q ≤ 5625/10000) :
    y+a+v<2/3 ∧ y+a<2*v ∧
    2*(y+a+v+q-1)+a-v ≤ -(25:ℝ)/1000 ∧
    2*(y+a+v+q-1)-y ≤ -(355:ℝ)/100000 := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

theorem sls_first (y a v q : ℝ)
    (hy : y ≤ 26005/100000) (ha : a ≤ 29/10000)
    (hv : v ≤ 3028/10000) (hq : 5624/10000 ≤ q) :
    y+a+v-q ≤ 335/100000 ∧ y+2*a+2*v ≤ 87145/100000 := by constructor <;> linarith

theorem sls_second (y a v q : ℝ)
    (hy : y ≤ 26705/100000) (ha : a ≤ 59/10000)
    (hv : v ≤ 2958/10000) (hq : 5624/10000 ≤ q) :
    y+a+v-q ≤ 635/100000 ∧ y+2*a+2*v ≤ 87145/100000 := by constructor <;> linarith

theorem sls_fibre (y a v q : ℝ)
    (hy : 26695/100000 ≤ y)
    (hv : 2939/10000 < v) (hq : q ≤ 5625/10000)
    (hr : y+a+v-q < 1/100000) :
    a < 166/100000 ∧ v+a < 29556/100000 := by
  constructor <;> linarith

theorem sls_complement (p v a d : ℝ)
    (hp : 49995/100000 ≤ p) (hd : d=p-v)
    (hv : v+a < 29556/100000) :
    20439/100000+a < d := by linarith

theorem sls_corner (y a v q : ℝ)
    (hy : 25995/100000 ≤ y) (hq : q ≤ 5625/10000)
    (hr : y+a+v-q < 1/100000) :
    v+a < 30256/100000 := by linarith

end GoldbachCollab.MajorBridge
end
