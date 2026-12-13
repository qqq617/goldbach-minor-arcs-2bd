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


/-! Integer displacements, local coordinates and probabilities in note 428. -/

theorem copstep_return (k h : ℤ) (hk : k ≠ 0) : k*h=0 ↔ h=0 := by
  simp [hk]

theorem copstep_unit (p k v t h : ℤ) (hv : k*v = 1+p*t) :
    p ∣ k*h ↔ p ∣ h := by
  constructor
  · rintro ⟨w,hw⟩
    refine ⟨v*w-t*h, ?_⟩
    linear_combination v*hw - h*hv
  · exact fun e => dvd_mul_of_dvd_right e k

theorem copstep_change (p k v t n h : ℤ) (hv : k*v=1+p*t) :
    p ∣ n+k*h ↔ p ∣ v*n+h := by
  constructor
  · rintro ⟨w,hw⟩
    refine ⟨v*w-t*h, ?_⟩
    linear_combination v*hw - h*hv
  · rintro ⟨w,hw⟩
    refine ⟨k*w-t*n, ?_⟩
    linear_combination k*hw - n*hv

theorem copstep_repeat (p k v t n a b : ℤ) (hv : k*v=1+p*t)
    (ha : p ∣ n+k*a) (hb : p ∣ n+k*b) : p ∣ a-b := by
  have h := dvd_sub ((copstep_change p k v t n a hv).mp ha)
                     ((copstep_change p k v t n b hv).mp hb)
  rwa [add_sub_add_left_eq_sub] at h

theorem copstep_class (r j k d : ℤ) :
    (r+k*j)+k*d = r+k*(j+d) := by ring

theorem copstep_block (l j d H : ℤ) (a : l ≤ j) (b : j < l+H)
    (c : -H ≤ d) (e : d ≤ H) :
    l-H ≤ j+d ∧ j+d < l+2*H := by constructor <;> linarith

theorem copstep_compress (w : ℝ) (hw : 0 < w) (M t c : ℕ) :
    w^(M+t+c) / w^M = w^(t+c) := by
  rw [Nat.add_assoc, pow_add]
  field_simp

theorem copstep_mass (V Y : ℝ) (hv : 0 < V) (h : 0 ≤ Y) (hh : Y ≤ V) (M : ℕ) :
    (1/V)^M * Y^M ≤ 1 := by
  rw [← mul_pow,one_div,inv_mul_eq_div]
  exact pow_le_one₀ (by positivity) ((div_le_one hv).mpr hh)

theorem copstep_exp (d : ℝ) (hd : d ≤ 47/100) : 52/100+d ≤ 1-1/100 := by linarith

end GoldbachCollab.MajorBridge
end
