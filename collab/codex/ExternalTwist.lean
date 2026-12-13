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


/- Local formulae for the additional prime in 435. -/

theorem xtwist_cong (s b w a r u v i j : ℤ) (hs : s ∣ b*s)
    (hu : i*r ≡ 1 [ZMOD s]) (hv : j*v ≡ 1 [ZMOD s])
    (w₀ : ℤ) (hw : w₀*w ≡ 1 [ZMOD s])
    (h : w*a*i ≡ w*u*j [ZMOD b*s]) : a*v ≡ u*r [ZMOD s] := by
  have h' := (h.of_dvd hs).mul_right (r*v)
  rw [show w*a*i*(r*v) = w*(a*v)*(i*r) by ring,
      show w*u*j*(r*v) = w*(u*r)*(j*v) by ring] at h'
  have z := ((hu.mul_left (w*(a*v))).symm.trans h').trans (hv.mul_left (w*(u*r)))
  simp only [mul_one] at z
  have h'' := z.mul_left w₀
  rw [← mul_assoc, ← mul_assoc w₀ w (u*r)] at h''
  simpa only [one_mul] using
    (((hw.mul_right (a*v)).symm.trans h'').trans (hw.mul_right (u*r)))

theorem xtwist_plain (C V I T u : ℝ) (hc : 0 < C) (hv : 0 < V) (hi : 0 < I) :
    (u*(C*V^2/I))*T/(C*V^2) = u*T/I := by field_simp

theorem xtwist_columns (X Y U b₁ b₂ : ℝ)
    (hu : U ≠ 0) (h₁ : b₁ ≠ 0) (h₂ : b₂ ≠ 0) :
    U^2*(X/(b₁*U))*(Y/(b₂*U)) = X*Y/(b₁*b₂) := by field_simp

theorem xtwist_large (S b R Y U v d z : ℝ) (hs : 0 < S) (hy : 0 < Y) (hu : 0 < U) :
    z/U*(1+v*S*d/U^2)*(1+b*S*U/Y)*(1+U*R/S) =
    z*(1/U+b*S/Y+R/S+b*U*R/Y) +
      v*z*d*(S/U^3+b*S^2/(Y*U^2)+R/U^2+b*S*R/(Y*U)) := by
  field_simp
  ring

theorem xtwist_small (X Y S b U b₁ b₂ : ℝ) (hx : 0 < X) (hy : 0 < Y)
    (h₂ : 0 < b₂) :
    (1+Y*b₁/(X*b₂))*(1+b*S*b₂*U/Y) =
      1+Y*b₁/(X*b₂)+b*S*b₂*U/Y+b*S*b₁*U/X := by
  field_simp
  ring

theorem xtwist_transfer (X Y r b : ℝ) (hx : 0 < X) (hy : 0 < Y) (hr : 0 < r) :
    X*Y/(r^4)^3*(b*r+b*r^6/Y+Y/X+b*r^5/X) =
      b*X*Y/r^11+b*X/r^6+Y^2/r^12+b*Y/r^7 := by
  field_simp

theorem xtwist_young (r b Y : ℝ) (hr : 0 < r) (hb : 0 ≤ b) (h : b ≤ r^2) :
    2*b*Y/r^7 ≤ b+Y^2/r^12 := by
  field_simp
  nlinarith [sq_nonneg (b*r^5-Y),
    mul_nonneg (mul_nonneg hb (sub_nonneg.mpr h)) (pow_nonneg hr.le 10)]

end GoldbachCollab.MajorBridge
end
