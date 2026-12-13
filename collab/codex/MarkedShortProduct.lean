import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Int.ModEq
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge

/-! The intermediate scale bounds and the two congruences used in 417. -/

theorem markprod_compat (a l delta n : ℕ) (ha : Nat.Coprime delta a)
    (hl : l ∣ n) (hp : l * delta ∣ a * n) (h : 0 < l) : l * delta ∣ n := by
  obtain ⟨b, rfl⟩ := hl
  rw [mul_left_comm a l] at hp
  exact mul_dvd_mul_left l (ha.dvd_of_dvd_mul_left (Nat.dvd_of_mul_dvd_mul_left h hp))

theorem markprod_crt (a u v l delta g r t i j m : ℤ)
    (hd : u - v = l*delta*g) (hi : v*r*i - 1 = u*t*j)
    (hm : u*m = a*(1+l*delta*g*r*i)) (hu : u ≠ 0) :
    u*m - a = (l*delta*r)*(a*g*i) ∧ v*m - a = (l*delta*t)*(a*g*j) := by
  constructor
  · rw [hm]; ring
  · apply mul_left_cancel₀ hu
    linear_combination v*hm - a*hd + a*l*delta*g*hi

theorem markprod_diag (f q s : ℝ) :
    2*f + (2*q+f-1) - s = 3*f + 2*q - s - 1 := by ring

theorem markprod_zero (n r s q f h : ℝ) (hf : f = n+r-q) :
    f + 2*h - ((n+r-s)+s) = 2*h-q := by rw [hf]; ring

theorem markprod_same (f q s : ℝ) :
    2*f + 2*(2*q+f-1) - (q+f) + 0.25 + f/4 - s/2 =
      3*q + 3.25*f - 1.75 - s/2 := by ring

theorem markprod_bounds (q s f : ℝ) (hq : 0.529 ≤ q) (hu : q ≤ 0.6015)
    (hf : 0.00015 ≤ f) (hd : 3*f+2*q-s ≤ 0.9998)
    (hp : q+f+1.5*s ≤ 0.9998) (ht : q+1.25*f+s/2 ≤ 0.7498) :
    5.5*f+4*q ≤ 2.4994 ∧ f < 0.070 ∧ q+f < 0.61849 ∧
    0.05815 ≤ 2*q+f-1 ∧ 2*q+f-1 < s ∧ s < 0.314 ∧
    2*(2*q+f-1)-q < -0.1615 ∧ 3*q+3.25*f-1.75-s/2 < -0.0173 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> linarith

theorem markprod_orig (q s f : ℝ) (hu : q ≤ 0.5625)
    (hd : 3*f+2*q-s ≤ 0.9998) (ht : q+1.25*f+s/2 ≤ 0.7498) :
    q+f < 0.60785 := by linarith

theorem markprod_lower (q s f h : ℝ) (hh : h = 2*q+f-1)
    (hq : 0.529 ≤ q) (hd : 3*f+2*q-s ≤ 0.9998)
    (hp : q+f+1.5*s ≤ 0.9998) :
    q+1.25*f+s/2-0.75+(10*s-27*h)/134 < -0.0059 ∧
    q+1.25*f+s/2-0.75+(20*s-67*h)/134 < -0.024 := by
  constructor <;> linarith

theorem markprod_upper (q s f h : ℝ) (hh : h = 2*q+f-1)
    (hq : 0.529 ≤ q) (hs : s ≤ 0.279)
    (hp : q+f+1.5*s ≤ 0.9998) :
    q+f+1.5*s-1+(10*s-27*h)/134 < -0.0016 ∧
    q+f+1.5*s-1+(20*s-67*h)/134 < -0.0137 := by
  constructor <;> linarith

theorem markprod_nonzero (q s f h : ℝ) (hh : h = 2*q+f-1)
    (hq : 0.529 ≤ q) (hd : 3*f+2*q-s ≤ 0.9998)
    (ht : q+1.25*f+s/2 ≤ 0.7498)
    (hp : q+f+1.5*s + max 0 (max ((10*s-27*h)/134) ((20*s-67*h)/134)) ≤ 0.9998) :
    q+f+1.5*s-1+max 0 (0.25+f/4-s) +
      max 0 (max ((10*s-27*h)/134) ((20*s-67*h)/134)) ≤ -0.0002 := by
  have hb : q+f+1.5*s ≤ 0.9998 := by
    exact le_trans (le_add_of_nonneg_right (le_max_left _ _)) hp
  obtain ⟨hl, hr⟩ := markprod_lower q s f h hh hq hd hb
  rcases max_choice (0:ℝ) (0.25+f/4-s) with h0 | h1
  · rw [h0]; linarith
  rw [h1]
  rcases max_choice (0:ℝ) (max ((10*s-27*h)/134) ((20*s-67*h)/134)) with h2 | h3
  · rw [h2]; linarith
  rw [h3]
  rcases max_choice ((10*s-27*h)/134) ((20*s-67*h)/134) with h4 | h5
  · rw [h4]; linarith
  · rw [h5]; linarith

end GoldbachCollab.MajorBridge
end
