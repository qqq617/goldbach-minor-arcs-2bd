import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.NormNum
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


set_option maxRecDepth 8192 in
theorem olp_log (x r : ℝ) (hr : 0 < r) (hx : r^256 ≤ x) :
    256*(1-r⁻¹) ≤ Real.log x := by
  have h := Real.log_le_sub_one_of_pos (inv_pos.mpr hr)
  rw [Real.log_inv] at h
  have hp : 0 < r^(256:ℕ) := pow_pos hr _
  have h₁ : Real.log (r^256) ≤ Real.log x := Real.log_le_log hp hx
  rw [Real.log_pow] at h₁
  norm_num at h₁
  linarith

set_option maxRecDepth 8192 in
theorem olp_hi : (307:ℝ)/1000 ≤ Real.log (34/25) := by
  have h := olp_log (34/25) (256000/255693) (by norm_num) (by norm_num)
  convert h using 1
  norm_num

set_option maxRecDepth 8192 in
theorem olp_lo : -(386:ℝ)/1000 ≤ Real.log (17/25) := by
  have h := olp_log (17/25) (256000/256386) (by norm_num) (by norm_num)
  convert h using 1
  norm_num

theorem olp_first (e : ℝ) (he : e ≤ 1/100000) :
    55/1000-1+34/25*(1+2*e)-34/25*Real.log (34/25) < -24/10000 := by
  linarith [olp_hi]

theorem olp_pair (e : ℝ) (he : e ≤ 1/100000) :
    2*(55/1000)-2+2*(17/25)*(1+2*e)-34/25*Real.log (17/25) < -49/10000 := by
  linarith [olp_lo]

theorem olp_gap (e : ℝ) (he : e ≤ 1/100000) :
    2*(55/1000)-12/100+4*e < -99/10000 := by linarith

theorem olp_window (x y a b h : ℝ) (hx : a-h < x) (hy : y ≤ b)
    (hab : 2*h < a-b) : h < x-y := by linarith

theorem olp_same {p a b g x y : ℕ} (hp : Nat.Prime p)
    (ha : a = g*x) (hb : b = g*y) (hx0 : 0 < x) (hy0 : 0 < y)
    (hx : x < p) (hy : y < p) : p ∣ a ↔ p ∣ b := by
  have h₁ : ¬ p ∣ x := fun h => not_le.mpr hx (Nat.le_of_dvd hx0 h)
  have h₂ : ¬ p ∣ y := fun h => not_le.mpr hy (Nat.le_of_dvd hy0 h)
  rw [ha,hb,hp.dvd_mul,hp.dvd_mul]
  simp [h₁,h₂]

theorem olp_two (S : Finset ℕ) (w : ℕ → ℤ) (s : ℤ) :
    ∑ i ∈ S, s*w i = s * ∑ i ∈ S, w i := by rw [Finset.mul_sum]
end GoldbachCollab.MajorBridge
end
