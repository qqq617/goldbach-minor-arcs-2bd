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


/-! The fixed list in 414, including the two normalizations. -/

theorem primetable_kernel (b x y s t u v : ℤ) (n : ℕ)
    (hs : x*s ≡ 1 [ZMOD n]) (ht : y*t ≡ 1 [ZMOD n]) :
    b*(u*x-v*y) ≡ b*(u*t-v*s)*(x*y) [ZMOD n] := by
  have he := (ht.mul_left (u*x)).sub (hs.mul_left (v*y))
  rw [mul_one, mul_one] at he
  apply (he.symm.mul_left b).trans
  have hid : b*(u*x*(y*t)-v*y*(x*s)) = b*(u*t-v*s)*(x*y) := by ring
  rw [hid]

theorem primetable_unique (s t u v : ℕ) (hs : Nat.Coprime s t)
    (hu : 0 < u) (hu' : u < s) : u*t ≠ v*s := by
  intro hh
  have he : s ∣ u*t := ⟨v, hh.trans (Nat.mul_comm v s)⟩
  exact (not_le.mpr hu') (Nat.le_of_dvd hu (hs.dvd_of_dvd_mul_right he))

theorem primetable_eta (S V B M : ℝ) (he : M = S*V*B)
    (hs : S ≠ 0) (hv : V ≠ 0) (hb : B ≠ 0) :
    S/M^2*(S*V) = 1/B*(1/(V*B)) := by
  rw [he]
  field_simp

theorem primetable_small (S V B M u : ℝ) (he : M = S*V*B)
    (hs : S ≠ 0) (hv : V ≠ 0) (hb : B ≠ 0) :
    S/M^2*(u*M*V^2) = 1/B*(u*V) := by
  rw [he]
  field_simp

theorem primetable_ratio (C D S H m z : ℝ) (he : C = D*S)
    (hd : D ≠ 0) (hs : S ≠ 0) (hh : H ≠ 0) (hm : m ≠ 0) :
    D*S*(m*z*H)/(C*D*m*H) = z/D := by
  rw [he]
  field_simp

theorem primetable_union (F S H T : ℝ) (he : S = F*T)
    (ht : T ≠ 0) : S*H/T^2 = F*(H/T) := by
  rw [he]
  field_simp

theorem primetable_tree (a b r : ℝ) (ha : a^2 ≤ r) (hb : b^2 ≤ r) :
    (a+b)^2 ≤ 4*r := by
  nlinarith [sq_nonneg (a-b)]

theorem primetable_local (x y z p e g f h d t E : ℝ)
    (hx : 0.22999 ≤ x) (hxy : x ≤ y) (hyz : y ≤ z) (hz : z ≤ 0.23001)
    (hp : 0.49999 ≤ p) (hp' : p ≤ 0.5)
    (he : 0.06249 ≤ e) (he' : e ≤ 0.0625)
    (hg : 0 ≤ g) (hg' : g ≤ 0.006)
    (hf : f = 1-y-z-p-g) (hh : h = 2*(p+e)+f-1)
    (hd : d = 1-x-y-z+e-g) (ht : t = x-f)
    (hE : E = x + t/2 + (1/4-x) + 7/64*f-d) :
    x/4 < x-h ∧ x-h < 3/5*x ∧ 7/32*(x+h)-h < -0.073 ∧
    x/4-(1-7/32)*h < -0.066 ∧ t+h-d-x < -0.24 ∧
    h-d+1/4-x/2+7/64*f < -0.068 ∧
    E < -0.0147 ∧ h-t ≤ -0.02495 ∧ f+h-t ≤ 0.01508-3*g ∧
    E+f+h-t ≤ -0.00809171875 := by
  repeat' apply And.intro
  all_goals linarith

end GoldbachCollab.MajorBridge
end
