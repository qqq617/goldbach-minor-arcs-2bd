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


def tcCap (q s f : ℝ) : Prop :=
  3*f+2*q-s ≤ 0.9998 ∧ q+1.25*f+s/2 ≤ 0.7498 ∧ q+f+1.5*s ≤ 0.9998

def tcPass (q s f : ℝ) : Prop := 0.00015 ≤ f ∧ tcCap q s f

theorem tc_mono (q a b f g : ℝ) (ha : a ≤ b) (hs : f-a ≤ g-b)
    (h : tcCap q b g) : tcCap q a f := by
  unfold tcCap at *
  obtain ⟨h₁,h₂,h₃⟩ := h
  exact ⟨by linarith,by linarith,by linarith⟩

theorem tc_top (t p e s : ℝ) :
    tcCap (p+e) s (s+t-p) ↔
      s ≤ min (min ((0.9998-3*t+p-2*e)/2) ((0.7498-1.25*t+p/4-e)*4/7))
             ((0.9998-t-e)*2/5) := by
  simp only [le_min_iff,tcCap]
  constructor
  · rintro ⟨h₁,h₂,h₃⟩
    exact ⟨⟨by linarith,by linarith⟩,by linarith⟩
  · rintro ⟨⟨h₁,h₂⟩,h₃⟩
    exact ⟨by linarith,by linarith,by linarith⟩

theorem tc_tail (p e X t w u v j₀ s j : ℝ)
    (hu : u ≤ s) (hv : s ≤ v) (hj : j₀ ≤ j) (hjp : j ≤ p/2)
    (h₁ : tcCap (p+e) (w-u) (w-u-j₀))
    (h₂ : tcCap (p+e) v (2*v-w-e+0.00015))
    (h₃ : tcCap (p+e) v (t+v-e-X+0.00015))
    (hl : p+2*e+0.0003 ≤ t+2*u) (hq : X+e+(p+e) ≤ 0.995)
    (ht : 2*(X+e)+p/2 ≤ 0.9998) :
    tcPass (p+e) (w-s) (w-s-j) ∨
    tcPass (p+e) s (s-e-j) ∨
    tcPass (p+e) s (t+s-(p+e)+j) ∨
    (p-X+0.00015 ≤ j ∧ 2*(X+e)+j ≤ 0.9998 ∧ X+e+(p+e) ≤ 0.995) := by
  by_cases h : j ≤ w-s-0.00015
  · exact Or.inl ⟨by linarith, tc_mono _ _ _ _ _ (by linarith) (by linarith) h₁⟩
  right
  by_cases h' : j ≤ s-e-0.00015
  · exact Or.inl ⟨by linarith, tc_mono _ _ _ _ _ hv (by linarith) h₂⟩
  right
  by_cases h'' : j ≤ p-X+0.00015
  · exact Or.inl ⟨by linarith, tc_mono _ _ _ _ _ hv (by linarith) h₃⟩
  exact Or.inr ⟨by linarith,by linarith,hq⟩

theorem tc_box_first (X Y w p e : ℝ)
    (hX : 0.3035 ≤ X) (hX' : X ≤ 0.3045) (hY : 0.2901 ≤ Y) (hY' : Y ≤ 0.2921)
    (hw : 0.4044 ≤ w) (hp : 0.4976 ≤ p) (hp' : p ≤ 0.4986) (he : e ≤ 0.0597) :
    0.00015 ≤ w/2+X-p ∧ 0.00015 ≤ 0.22+Y-p ∧
    tcCap (p+e) 0.22 (0.22+X-p) ∧ tcCap (p+e) 0.25 (0.25+Y-p) := by
  unfold tcCap
  exact ⟨by linarith, by linarith, ⟨by linarith,by linarith,by linarith⟩,
         ⟨by linarith,by linarith,by linarith⟩⟩

theorem tc_box_end (X y w p e v : ℝ)
    (hX : 0.3035 ≤ X) (hX' : X ≤ 0.3045) (hy : 0.1461 ≤ y) (hy' : y ≤ 0.1471)
    (hw : 0.4044 ≤ w) (hw' : w ≤ 0.4054) (hp : p ≤ 0.4986)
    (he : e ≤ 0.0597) (hv : v ≤ p+e+0.0002-X) :
    tcCap (p+e) (w-0.25) (w-0.25-(y-0.0005)) ∧
    tcCap (p+e) v (2*v-w-e+0.00015) ∧
    tcCap (p+e) v (y+v-e-X+0.00015) ∧ p+2*e+0.0003 ≤ y+2*0.25 ∧
    X+e+(p+e) ≤ 0.995 ∧ 2*(X+e)+p/2 ≤ 0.9998 := by
  unfold tcCap
  exact ⟨⟨by linarith,by linarith,by linarith⟩,
         ⟨by linarith,by linarith,by linarith⟩,
         ⟨by linarith,by linarith,by linarith⟩,
         by linarith,by linarith,by linarith⟩

#print axioms tc_mono
#print axioms tc_top
#print axioms tc_tail
#print axioms tc_box_first
#print axioms tc_box_end

end GoldbachCollab.MajorBridge
end
