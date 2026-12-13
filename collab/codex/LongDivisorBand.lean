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


theorem ld_eliminate (b u c r f : ℝ) :
    b+u*f ≤ c+r*f ↔ (u-r)*f ≤ c-b := by
  constructor <;> intro h <;> linarith

theorem ld_interval (x y p w d : ℝ)
    (h : 1-x-5*y/2-p+w ≥ 0.00025) :
    d ≤ 1-x-5*y/2-0.0001 ∨ p-w+0.00015 ≤ d := by
  rcases le_total d (1-x-5*y/2-0.0001) with h₁|h₁
  · exact Or.inl h₁
  · right; linarith

theorem ld_low (y p e d : ℝ)
    (y₀ : 0.259 ≤ y) (y₁ : y ≤ 0.261) (p₁ : p ≤ 0.5)
    (e₀ : 0.0615 ≤ e) (e₁ : e ≤ 0.0625)
    (d₀ : 0.1538 ≤ d) (d₁ : d ≤ 0.195) :
    let q := p+e
    let f := y-e-d
    0.00015 ≤ f ∧ 3*f+2*q-y ≤ 0.9998 ∧
    q+5*f/4+y/2 ≤ 0.7498 ∧ q+f+3*y/2 ≤ 0.9998 := by
  dsimp
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

theorem ld_high (w p e d : ℝ)
    (w₁ : w ≤ 0.309) (p₁ : p ≤ 0.5) (e₁ : e ≤ 0.0625)
    (d₀ : p-w+0.00015 ≤ d) (d₁ : d ≤ p/2) :
    w+e+d-(p+e) ≥ 0.00015 ∧ 2*(w+e)+d ≤ 0.9998 ∧
    w+e+(p+e) ≤ 0.995 ∧ d ≤ 0.25 := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

theorem ld_central (x y q d : ℝ)
    (x₀ : 0.149 ≤ x) (y₀ : 0.259 ≤ y) (y₁ : y ≤ 0.261)
    (q₀ : 0.5605 ≤ q) (q₁ : q ≤ 0.5625)
    (d₀ : 0.195 ≤ d) (d₁ : d ≤ 1-x-5*y/2-0.0001) :
    let f := x+y+d-q
    let h := 2*q+f-1
    let a := (0.018:ℝ)
    let m := (0.0001:ℝ)
    2*a+m ≤ f ∧ f+m ≤ 0.1336 ∧ 3*a+m ≤ 0.1336 ∧ q+f+a+m ≤ 2/3 ∧
    8*a+m ≤ y ∧ 4*a+m ≤ h ∧ 7*y/25+a+m ≤ h ∧ 23*a+16*m ≤ 9*(y-h) ∧
    3*a/2+y/4+m ≤ 2*q-1 ∧ 2*f+h-y+m ≤ a ∧ 2*h+a+m ≤ q ∧
    5*f+8*h-4*q+1-2*y+4*m ≤ a ∧ q+f+3*y/2+m ≤ 1 ∧
    4*q+5*f+2*y-3+4*m ≤ a := by
  dsimp
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem ld_defect (x y p w d : ℝ)
    (hx : 0.14995 ≤ x ∧ x ≤ 0.15005)
    (hy : 0.25995 ≤ y ∧ y ≤ 0.26005)
    (hw : 0.29995 ≤ w ∧ w ≤ 0.30005) (hp : 0.49995 ≤ p ∧ p ≤ 0.5)
    (h₁ : 1-x-5*y/2-0.0001 < d) (h₂ : d < p-w+0.00015) :
    0.199725 < d ∧ d < 0.2002 ∧ 0.2998 < p-d ∧ p-d < 0.300275 := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith
end GoldbachCollab.MajorBridge
end
