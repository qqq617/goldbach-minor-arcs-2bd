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

theorem amr_split_error (t0 t1 j0 j1 c : ℝ) (k : ℝ) :
    (t1+t0)-c = (t1-j1/k)+(t0-j0/k)+((j1+j0)/k-c) := by
  rw [add_div]
  ring

theorem amr_absent_bound (t j k : ℝ) (ht : 0 ≤ t) (hj : 0 ≤ j)
    (hk : 0 < k) :
    |t - j/k| ≤ t+j/k := by
  rw [abs_le]
  have h : 0 ≤ j/k := by positivity
  constructor <;> linarith

theorem amr_branches (p : ℝ) (hp : 2 < p) :
    1-2/p = (1-1/p)*(1-1/(p-1)) := by
  have hp0 : p ≠ 0 := by linarith
  have hp1 : p-1 ≠ 0 := by linarith
  field_simp
  ring

theorem amr_one_prime (p : ℝ) (hp : 2 < p) :
    0 < 1-1/(p-1) ∧ 1-1/(p-1) ≤ 1-1/p := by
  have h0 : 0 < p-1 := by linarith
  have h1 : 0 < p := by linarith
  constructor
  · rw [sub_pos,div_lt_iff₀ h0]
    linarith
  · gcongr
    linarith

theorem amr_units (p : ℤ) (x y a z : ℤ)
    (h : p ∣ x) (hv : p ∣ y)
    (he : a=z*x+y) :
    p ∣ a := by
  rw [he]
  exact dvd_add (dvd_mul_of_dvd_right h z) hv

theorem amr_phi_loss (φ j k z : ℝ) (h : φ ≠ 0)
    (hj : j ≠ 0) (hk : k ≠ 0) :
    z/(φ*j) - z/(φ*k) = z/(φ*k)*(k/j-1) := by
  field_simp

theorem amr_short_endpoint (r v : ℝ)
    (hr : r ≤ 1/4) (hv : 63/64 ≤ r+v) :
    2*(1/10)+1/2 < v ∧ 2/3 < v := by
  constructor <;> linarith

theorem amr_rankin (b j k : ℝ) (hb : 0 < b) (hj : 0 < j) (hk : 0 < k)
    (h : b ≤ j) :
    1/(j*k) ≤ (1/b)*(j/(j*k)) := by
  rw [one_div b,←mul_div_assoc, inv_mul_eq_div]
  exact div_le_div_of_nonneg_right ((le_div_iff₀ hb).mpr (by simpa using h))
    (by positivity)

theorem amr_log_saving (e γ : ℝ) (he : 0 < e) (hγ : 1/2-e/4 < γ) :
    -γ+e/4 < -1/2+e := by linarith

end GoldbachCollab.MajorBridge
end
