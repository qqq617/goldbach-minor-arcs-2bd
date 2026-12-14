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


theorem ldpr_factor (d s a n : ℕ) (hd : d ∣ s) (hs : s=a*n) :
    d ∣ a*n := hs ▸ hd

theorem ldpr_fix (u v j x c n m : ℤ)
    (hc : u*c+v*n=1) (h : x-j*c=m*n) :
    n ∣ u*x-j := ⟨u*m-v*j,by linear_combination u*h+j*hc⟩

theorem ldpr_ray (c x k u v : ℤ) (h : u*c+v*x=1) (hx : x=k*c) :
    c ∣ 1 := ⟨u+v*k,by linear_combination -h+v*hx⟩

theorem ldpr_large (s h d : ℝ) (hh : 0<h) (hd : 0<d) (he : s/h≤d) :
    h+s/d≤2*h := by
  have h₀ := (div_le_iff₀ hh).mp he
  have : s/d ≤ h := (div_le_iff₀ hd).mpr (by nlinarith)
  linarith

theorem ldpr_envelope (s h d : ℝ) (hh : 0<h) (hd : 0<d) (he : d≤s/h) :
    h+s/d≤2*(s/d) := by
  have h₀ := (le_div_iff₀ hh).mp he
  have : h≤s/d := (le_div_iff₀ hd).mpr (by nlinarith)
  linarith

theorem ldpr_local (t v s h d : ℝ) (hd : 0<d) (hs : 0<s)
    (hh : 0<h) (hv : v=s/h) :
    (t/d)^2*v*(s*h/d)^2=t^2*v*(s*h)^2/d^4 ∧
    (t/v)^2*v*s^4=t^2*v*(s*h)^2 := by
  rw [hv]
  constructor <;> field_simp

theorem ldpr_one (s h d v : ℝ) (hd : 0<d) (hs : 0<s)
    (hh : 0<h) (he : h≤s) (hv : v=s/h) :
    v*(s*h/d)^4 ≤ s^4*(s*h)^2/d^4 := by
  rw [hv]
  field_simp
  nlinarith

theorem ldpr_four (x y : ℝ) :
    (x+y)^4≤8*(x^4+y^4) := by
  have a : (x+y)^2 ≤ 2*(x^2+y^2) := by nlinarith [sq_nonneg (x-y)]
  have b : ((x+y)^2)^2 ≤ (2*(x^2+y^2))^2 := by
    nlinarith [sq_nonneg (x+y)]
  nlinarith [sq_nonneg (x^2-y^2)]

end GoldbachCollab.MajorBridge
end
