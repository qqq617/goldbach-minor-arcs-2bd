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


theorem ri_free (p e t s : ℝ) :
    (0.0002 ≤ s-t-e ∧
      3*s+e+t+max 0 (0.5-2*s)+max 0 (s+2*p-2*t-1) ≤ 0.9998) ↔
    (4*s+e+2*p+max 0 (0.5-2*s)-1.9998 ≤ t ∧
     t ≤ s-e-0.0002 ∧ t ≤ 0.9998-3*s-e-max 0 (0.5-2*s)) := by
  have h₁ := le_max_left (0 : ℝ) (s+2*p-2*t-1)
  have h₂ := le_max_right (0 : ℝ) (s+2*p-2*t-1)
  constructor
  · rintro ⟨ha,hb⟩
    exact ⟨by linarith,by linarith,by linarith⟩
  · rintro ⟨ha,hb,hc⟩
    refine ⟨by linarith,?_⟩
    rcases max_choice (0 : ℝ) (s+2*p-2*t-1) with h|h <;> linarith

theorem ri_left (q s f : ℝ) :
    let h := 2*q+f-1
    let b := 0.9998-q-1.5*s
    (3*f+2*q-s ≤ 0.9998 ∧ q+1.25*f+s/2 ≤ 0.7498 ∧
      q+f+1.5*s+max (max 0 ((10*s-27*h)/134)) ((20*s-67*h)/134) ≤ 0.9998) ↔
    (f ≤ (0.9998+s-2*q)/3 ∧ f ≤ (4*(0.7498-q)-2*s)/5 ∧ f ≤ b ∧
      f ≤ (134*b-10*s+27*(2*q-1))/107 ∧
      f ≤ (134*b-20*s+67*(2*q-1))/67) := by
  dsimp
  have h₁ := le_max_left (0 : ℝ) ((10*s-27*(2*q+f-1))/134)
  have h₂ := le_max_right (0 : ℝ) ((10*s-27*(2*q+f-1))/134)
  have h₃ := le_max_left (max (0 : ℝ) ((10*s-27*(2*q+f-1))/134)) ((20*s-67*(2*q+f-1))/134)
  have h₄ := le_max_right (max (0 : ℝ) ((10*s-27*(2*q+f-1))/134)) ((20*s-67*(2*q+f-1))/134)
  constructor
  · rintro ⟨ha,hb,hc⟩
    exact ⟨by linarith,by linarith,by linarith,by linarith,by linarith⟩
  · rintro ⟨ha,hb,hc,hd,he⟩
    refine ⟨by linarith,by linarith,?_⟩
    rcases max_choice (0 : ℝ) ((10*s-27*(2*q+f-1))/134) with h|h <;>
      rcases max_choice (max (0 : ℝ) ((10*s-27*(2*q+f-1))/134)) ((20*s-67*(2*q+f-1))/134) with hh|hh <;> linarith

theorem ri_old (v q s : ℝ) :
    let z := 1.9998-v-q-7/96
    (v+q+4*s+7/96+4*max 0 (0.25-s)/3 ≤ 1.9998) ↔
    (s ≤ z/4 ∧ s ≤ (3*z-1)/8) := by
  dsimp
  have h₁ := le_max_left (0 : ℝ) (0.25-s)
  have h₂ := le_max_right (0 : ℝ) (0.25-s)
  constructor
  · intro h
    exact ⟨by linarith,by linarith⟩
  · rintro ⟨ha,hb⟩
    rcases max_choice (0 : ℝ) (0.25-s) with h|h <;> linarith

theorem ri_new (v q s : ℝ) :
    let f := v+s-q
    let h := v+s+q-1
    (3*f ≤ s ∧ s ≤ 2*h ∧
      v+q+4*s+2*max 0 (0.25-s)+max 0 (11*s/17-h) ≤ 1.9998) ↔
    (2-2*v-2*q ≤ s ∧ s ≤ 3*(q-v)/2 ∧ s ≤ (1.9998-v-q)/4 ∧
     s ≤ (1.4998-v-q)/2 ∧ s ≤ 17*0.9998/62 ∧ s ≤ 17*0.4998/28) := by
  dsimp
  have h₁ := le_max_left (0 : ℝ) (0.25-s)
  have h₂ := le_max_right (0 : ℝ) (0.25-s)
  have h₃ := le_max_left (0 : ℝ) (11*s/17-(v+s+q-1))
  have h₄ := le_max_right (0 : ℝ) (11*s/17-(v+s+q-1))
  constructor
  · rintro ⟨ha,hb,hc⟩
    exact ⟨by linarith,by linarith,by linarith,by linarith,by linarith,by linarith⟩
  · rintro ⟨ha,hb,hc,hd,he,hf⟩
    refine ⟨by linarith,by linarith,?_⟩
    rcases max_choice (0 : ℝ) (0.25-s) with h|h <;>
      rcases max_choice (0 : ℝ) (11*s/17-(v+s+q-1)) with hh|hh <;> linarith

theorem ri_reflect (p j g a b : ℝ) :
    a ≤ p-j+g ∧ p-j+g ≤ b ↔ p-b+g ≤ j ∧ j ≤ p-a+g := by
  constructor <;> rintro ⟨ha,hb⟩ <;> exact ⟨by linarith,by linarith⟩

#print axioms ri_free
#print axioms ri_left
#print axioms ri_old
#print axioms ri_new
#print axioms ri_reflect

end GoldbachCollab.MajorBridge
end
