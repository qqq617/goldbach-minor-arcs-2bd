import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A finite Fourier partition with a quantitative concentration bound. -/
open Finset Filter
open scoped Classical Topology
noncomputable section
namespace GoldbachCollab.MajorBridge

open scoped ComplexConjugate
def unitExp (x : ℝ) := Complex.exp (Complex.I * ((2 * Real.pi * x:ℝ):ℂ))
def partialWave (m : ℕ) (x : ℝ) := ∑ j ∈ range m, unitExp (j*x)
def fejer (m : ℕ) (x : ℝ) : ℝ := ‖partialWave m x‖^2 / (m:ℝ)^2

theorem unitExp_norm (x : ℝ) : ‖unitExp x‖ = 1 := Complex.norm_exp_I_mul_ofReal _

theorem unitExp_add (x y : ℝ) : unitExp (x+y) = unitExp x * unitExp y := by
  simp only [unitExp,mul_add,Complex.ofReal_add,Complex.exp_add]

theorem unitExp_neg (x : ℝ) : unitExp (-x) = conj (unitExp x) := by
  unfold unitExp
  rw [← Complex.exp_conj,map_mul,Complex.conj_I,Complex.conj_ofReal,mul_neg,Complex.ofReal_neg,
    neg_mul,mul_neg]

theorem unitExp_nat_mul (n : ℕ) (x : ℝ) : unitExp (n*x) = unitExp x ^ n := by
  unfold unitExp
  rw [←Complex.exp_nat_mul]
  push_cast
  ring_nf

theorem unitExp_nat (n : ℕ) : unitExp n = 1 := by
  have h : unitExp 1 = 1 := by
    unfold unitExp
    push_cast
    rw [mul_one,mul_comm,Complex.exp_two_pi_mul_I]
  simpa only [mul_one,h,one_pow] using unitExp_nat_mul n 1

theorem unitExp_chord (x : ℝ) :
    ‖unitExp x - 1‖ = 2 * |Real.sin (Real.pi*x)| := by
  rw [unitExp,Complex.norm_exp_I_mul_ofReal_sub_one,show 2*Real.pi*x/2= Real.pi*x by ring,
    Real.norm_eq_abs,abs_mul]
  norm_num

theorem sin_distance {x r : ℝ} (hr : 0 < r) (hl : r ≤ |x|) (hu : r ≤ 1-|x|) :
    2*r ≤ |Real.sin (Real.pi*x)| := by
  have h1 (y : ℝ) (hy : r ≤ y) (hy' : y ≤ 1/2) :
      2*r ≤ Real.sin (Real.pi*y) := by
    have h := Real.le_sin_mul (show 0 ≤ 2*y by linarith) (by linarith)
    rw [show Real.pi/2*(2*y)=Real.pi*y by ring] at h
    linarith
  have h2 : 2*r ≤ Real.sin (Real.pi*|x|) := by
    by_cases h : |x| ≤ 1/2
    · exact h1 _ hl h
    have hx := h1 _ hu (by linarith)
    rwa [mul_one_sub,Real.sin_pi_sub] at hx
  rcases le_total 0 x with hx|hx
  · rw [abs_of_nonneg hx] at h2
    exact h2.trans (le_abs_self _)
  · rw [abs_of_nonpos hx,mul_neg,Real.sin_neg] at h2
    exact h2.trans (neg_le_abs _)

theorem unitExp_ne {x r : ℝ} (hr : 0 < r) (hl : r ≤ |x|) (hu : r ≤ 1-|x|) :
    unitExp x ≠ 1 := by
  have h := unitExp_chord x
  intro he
  rw [he,sub_self,norm_zero] at h
  linarith [sin_distance hr hl hu]

theorem partialWave_geom {x r : ℝ} (hr : 0 < r) (hl : r ≤ |x|) (hu : r ≤ 1-|x|) (m : ℕ) :
    partialWave m x = (unitExp (m*x) - 1) / (unitExp x - 1) := by
  simp only [partialWave,unitExp_nat_mul,geom_sum_eq (unitExp_ne hr hl hu)]

theorem fejer_nonneg (m : ℕ) (x : ℝ) : 0 ≤ fejer m x := by unfold fejer; positivity

theorem fejer_le {x r : ℝ} (hr : 0 < r) (hl : r ≤ |x|) (hu : r ≤ 1-|x|) (m : ℕ) :
    fejer m x ≤ (1/r)^2 / (m:ℝ)^2 := by
  apply div_le_div_of_nonneg_right _ (sq_nonneg _)
  apply pow_le_pow_left₀ (norm_nonneg _)
  rw [partialWave_geom hr hl hu,norm_div,unitExp_chord x]
  have hb := sin_distance hr hl hu
  rw [div_le_div_iff₀ (by linarith) hr]
  have h1 : ‖unitExp (m*x)-1‖ ≤ 2 :=
    (norm_sub_le ..).trans (by rw [unitExp_norm,norm_one]; norm_num)
  exact (mul_le_mul_of_nonneg_right h1 hr.le).trans (by linarith)

theorem fejer_expansion (m : ℕ) (x : ℝ) :
    (fejer m x : ℂ) =
      (∑ j ∈ range m, ∑ k ∈ range m, unitExp (((j:ℝ)-k)*x)) / (m:ℂ)^2 := by
  rw [fejer,Complex.ofReal_div,Complex.ofReal_pow (m:ℝ),Complex.ofReal_natCast,
    ← Complex.normSq_eq_norm_sq,← Complex.mul_conj]
  unfold partialWave
  rw [map_sum,sum_mul_sum]
  congr 1
  refine sum_congr rfl fun j _ => sum_congr rfl fun k _ => ?_
  rw [sub_mul,sub_eq_add_neg,unitExp_add,unitExp_neg]

end GoldbachCollab.MajorBridge
end
