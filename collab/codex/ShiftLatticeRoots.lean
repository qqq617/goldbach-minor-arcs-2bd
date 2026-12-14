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


theorem slr_equal_slopes (A u v l w z i : ℤ)
    (hu : u*i ≡ 1 [ZMOD A]) (hv : v ≡ l*u [ZMOD A]) :
    u*z ≡ v*w [ZMOD A] ↔ z ≡ l*w [ZMOD A] := by
  constructor
  · intro h
    have h1 := (h.trans (hv.mul_right w)).mul_left i
    rw [show i*(u*z) = (u*i)*z by ring,
        show i*(l*u*w) = (u*i)*(l*w) by ring] at h1
    have h2 := ((hu.mul_right z).symm.trans h1).trans (hu.mul_right (l*w))
    simpa only [one_mul] using h2
  · intro h
    have h1 := h.mul_left u
    rw [show u*(l*w)=l*u*w by ring] at h1
    exact h1.trans (hv.mul_right w).symm

theorem slr_completion (A u v c d : ℤ) (h : u*d - v*c = A) :
    u*d ≡ v*c [ZMOD A] := by
  rw [Int.modEq_iff_dvd]
  exact ⟨-1, by linarith⟩

theorem slr_coordinates (A u v c d w z i j : ℤ)
    (h : u*d - v*c = A) (ha : A ≠ 0)
    (hi : w*d-z*c=A*i) (hj : u*z-v*w=A*j) :
    u*i+c*j=w ∧ v*i+d*j=z := by
  constructor
  · apply mul_left_cancel₀ ha
    linear_combination -u*hi - c*hj + w*h
  · apply mul_left_cancel₀ ha
    linear_combination -v*hi - d*hj + z*h

theorem slr_det (A u v c d x y s t : ℤ) (h : u*d - v*c = A) :
    (u*x+c*y)*(v*s+d*t)-(v*x+d*y)*(u*s+c*t) = A*(x*t-y*s) := by
  linear_combination (x*t-y*s)*h

theorem slr_forced_line (p u c x y w z : ℤ)
    (hp : p ∣ u*x+c*y) (hq : p ∣ u*w+c*z) :
    p ∣ u*(x*z-y*w) ∧ p ∣ c*(x*z-y*w) := by
  constructor
  · rw [show u*(x*z-y*w) = (u*x+c*y)*z-(u*w+c*z)*y by ring]
    exact dvd_sub (dvd_mul_of_dvd_left hp _) (dvd_mul_of_dvd_left hq _)
  · rw [show c*(x*z-y*w) = (u*w+c*z)*x-(u*x+c*y)*w by ring]
    exact dvd_sub (dvd_mul_of_dvd_left hq _) (dvd_mul_of_dvd_left hp _)

theorem slr_second_coordinate (A u v c d x y : ℝ)
    (hu : u ≠ 0) (h : u*d - v*c = A) :
    v*x+d*y = v*(x+(c/u)*y)+A*y/u := by
  field_simp
  linear_combination y*h

theorem slr_ratio_variation (x y w z r t : ℝ)
    (h : x*z-y*w=1) (hr : x+r*y ≠ 0) (ht : x+t*y ≠ 0) :
    (w+r*z)/(x+r*y) - (w+t*z)/(x+t*y) =
      (r-t)/((x+r*y)*(x+t*y)) := by
  rw [div_sub_div _ _ hr ht]
  congr 1
  linear_combination (r-t)*h

theorem slr_slope (x y w z r : ℝ)
    (h : x+r*y ≠ 0) (h' : w+r*z ≠ 0) :
    z/(w+r*z) - y/(x+r*y) = (x*z-y*w)/((x+r*y)*(w+r*z)) := by
  rw [div_sub_div _ _ h' h]
  ring

theorem slr_local_density (p : ℝ) (hp : 0 < p) :
    (1 - 1/p^2)*(p/(p+1)) = 1-1/p := by
  have hpp : p+1 ≠ 0 := by positivity
  field_simp
  ring

theorem slr_scale (u v : ℝ) (hu : 12 ≤ u) (hu' : u ≤ 29) (hv : 70 ≤ v) :
    2*u ≤ u+v-11 ∧ v ≤ u+v-11 := by constructor <;> linarith

end GoldbachCollab.MajorBridge
end
