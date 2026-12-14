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


theorem mcc_divide_first (j g u v x y m : ℤ)
    (hg : g ≠ 0) (h : j=g*u) (hs : v*x+u*y=1) :
    j ∣ g*v*m ↔ u ∣ m := by
  constructor
  · rintro ⟨t,ht⟩
    rw [h] at ht
    have hm : v*m=u*t := by
      apply mul_left_cancel₀ hg
      linear_combination ht
    exact ⟨t*x+y*m,by linear_combination -m*hs + x*hm⟩
  · rintro ⟨t,ht⟩
    exact ⟨v*t,by rw [h,ht]; ring⟩

theorem mcc_intersection (l r j k x y : ℤ)
    (h : r ∣ l) (hh : j ∣ l)
    (hu : ∀ z, r ∣ z → j ∣ z → l ∣ z)
    (hk : r*x+k*y=1) :
    ∀ z, (r ∣ z ∧ j*k ∣ z) ↔ l*k ∣ z := by
  intro z
  constructor
  · rintro ⟨⟨u,hu'⟩,⟨v,hv⟩⟩
    have he : r*u=j*k*v := hu'.symm.trans hv
    have hd : r ∣ j*v := by
      exact ⟨j*v*x+u*y,by linear_combination -j*v*hk - y*he⟩
    obtain ⟨t,ht⟩ := hu (j*v) hd (dvd_mul_right _ _)
    exact ⟨t,by rw [hv]; linear_combination k*ht⟩
  · rintro ⟨t,ht⟩
    rw [ht]
    exact ⟨dvd_mul_of_dvd_left (dvd_mul_of_dvd_left h _) _,
           dvd_mul_of_dvd_left (mul_dvd_mul hh (dvd_refl k)) _⟩

theorem mcc_principal (y l k c : ℝ) (hl : l ≠ 0) (hk : k ≠ 0) :
    c*(y/(l*k)) - 1/k*(c*(y/l)) = 0 := by
  field_simp
  ring

theorem mcc_shifted_filtered (j k Q z u : ℤ)
    (hu : k*u ≡ 1 [ZMOD Q]) (h : j*k ≡ z [ZMOD Q]) :
    j ≡ z*u [ZMOD Q] := by
  have hh := h.mul_right u
  rw [mul_assoc j k u] at hh
  have hf := (hu.mul_left j).symm.trans hh
  simpa using hf

theorem mcc_residual_length (q y g t : ℝ)
    (hq : q ≤ 600) (hl : y+g+t ≤ 10) :
    390 ≤ 1000-y-g-t-q := by linarith

theorem mcc_burgess (v e : ℝ) (hv : 390 ≤ v) (he : e ≤ 1) :
    2*v/3+1000/9+e ≤ v-17 := by linarith

theorem mcc_cauchy_scale (y A J B : ℝ) (hy : y ≠ 0) :
    (A*y*J)*(A/y*B)=A^2*J*B := by
  field_simp

theorem mcc_absorb_cross (x y L : ℝ) (hx : 0 ≤ x)
    (h : x*y ≤ L^2) (hl : 0 ≤ L) : Real.sqrt x*Real.sqrt y ≤ L := by
  rw [←Real.sqrt_mul hx,Real.sqrt_le_iff]
  exact ⟨hl,h⟩

end GoldbachCollab.MajorBridge
end
