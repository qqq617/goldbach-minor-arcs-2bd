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
theorem alp_log (x r : ℝ) (hr : 0 < r) (hx : r^256 ≤ x) :
    256*(1-r⁻¹) ≤ Real.log x := by
  have h := Real.log_le_sub_one_of_pos (inv_pos.mpr hr)
  rw [Real.log_inv] at h
  have hp : 0 < r^(256:ℕ) := pow_pos hr _
  have h₁ : Real.log (r^256) ≤ Real.log x := Real.log_le_log hp hx
  rw [Real.log_pow] at h₁
  norm_num at h₁
  linarith

set_option maxRecDepth 8192 in
theorem alp_log_tilt : (17:ℝ)/10 ≤ Real.log (109561/20000) := by
  have h₁ := alp_log (123688/100000) (20480/20463) (by norm_num) (by norm_num)
  have h₂ : Real.log ((123688/100000)^8) ≤ Real.log (109561/20000) :=
    Real.log_le_log (by norm_num) (by norm_num)
  rw [Real.log_pow] at h₂
  norm_num at h₁ h₂
  linarith

theorem alp_w : (17:ℝ)/20 ≤ Real.log (Real.sqrt (331/100*(331/200))) := by
  rw [Real.log_sqrt (by norm_num : (0:ℝ) ≤ 331/100*(331/200))]
  rw [show (331:ℝ)/100*(331/200) = 109561/20000 by norm_num]
  linarith [alp_log_tilt]

theorem alp_exponent :
    ((331:ℝ)/100+2*(331/200)-1)/2 -
        331/100*Real.log (Real.sqrt (331/100*(331/200))) ≤ -35/10000 := by
  linarith [alp_w]

theorem alp_error (e d n w : ℝ) (hd : 0 < d) (he : e ≤ d/1000)
    (hn : n ≤ d/50) (hw : 17/20 ≤ w) :
    n+(331/100+4*(331/200))*e/2-3*d*w/4 < -3*d/5 := by
  nlinarith

theorem alp_grid (d y x n : ℝ) (h₁ : y ≤ x+1)
    (h₂ : 14 ≤ d) (h₃ : 331/100*x+d < n) :
    331/100*y+3*d/4 < n := by linarith

theorem alp_cap (d y x n : ℝ) (hd : 0 ≤ d) (h₁ : 14*y ≤ d)
    (h₂ : 0 ≤ x) (h₃ : 331/100*x+d < n) :
    331/100*y+3*d/4 < n := by linarith

theorem alp_square (a b t u v : ℝ) (h : t^2 = u*v) :
    (a*b*t)^2 = (a^2*u)*(b^2*v) := by
  rw [mul_pow, mul_pow, h]
  ring

theorem alp_onesided (n y d t : ℝ) (ht : 17/20 ≤ t)
    (hn : 331/100*y+3*d/4 ≤ n) :
    -t*n ≤ -t*(331/100*y+3*d/4) := by nlinarith
end GoldbachCollab.MajorBridge
end
