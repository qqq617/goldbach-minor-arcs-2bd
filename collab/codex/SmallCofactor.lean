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


/-! Local arithmetic and scale checks, 408. -/

set_option maxHeartbeats 1700000

theorem cofactor_reindex (a k m t : ℕ) (ha : 0 < a) (hk : 0 < k)
    (hm : 0 < m) (he : t = a*k*m) :
    (a*k ∣ t) ∧ (a*m ∣ t) ∧ t/(a*k) = m ∧ t/(a*m) = k := by
  have he' : t = a*m*k := by rw [he]; ring
  refine ⟨⟨m, he⟩, ⟨k, he'⟩, ?_, ?_⟩
  · rw [he, Nat.mul_div_cancel_left _ (Nat.mul_pos ha hk)]
  · rw [he', Nat.mul_div_cancel_left _ (Nat.mul_pos ha hm)]

theorem cofactor_local_series (z h : ℝ) :
    (1-z) * (1 + h*z + h*z^2 + h*z^3) = 1 + (h-1)*z - h*z^4 := by
  ring

theorem cofactor_coprime (p A n l e k m : ℕ)
    (hn : ∀ d : ℕ, d ∣ A → d ∣ n → d = 1) (hA : p ∣ A)
    (he : A = n + l*e*k*m) (hd : p ∣ k*m) : p = 1 := by
  have hx : p ∣ l*e*k*m := by
    rw [mul_assoc (l*e) k m]
    exact dvd_mul_of_dvd_right hd _
  exact hn p hA ((Nat.dvd_add_iff_left hx).mpr (he ▸ hA))

variable {x y p e t q b s f h r : ℝ}

theorem cofactor_scale (hp : p ≤ 0.5) (hq : p+e ≤ 0.5625)
    (hxy : x ≤ y) (hb : b = x+y) (ht : 0 ≤ t) (hr : r = 1-p+t)
    (hs : s ≤ t+e) (hc : 2*b+s < 1) (hf : b+s-r > 0)
    (hw : r ≤ 0.525 ∨ t ≤ 2*x+e+2*p-1.5+0.001) :
    0.5 ≤ r ∧ 0.4375 < b ∧ s ≤ 0.0875 ∧ b+r < 1 ∧
      2*b+r+2*s < 1.721 ∧ b+r+3*s+7/64+1/4 < 1.622 := by
  rcases hw with hw | hw <;> repeat' apply And.intro
  all_goals linarith

theorem cofactor_weil (hr : 0.5 ≤ r) (hs : s ≤ 0.0875) (hb : 0.4375 ≤ b)
    (hc : 2*b+s < 1) (hf : f = b+s-r) (hh : h = b+s+r-1) :
    f ≤ h ∧ f+h < s ∧ f+2*h+(s-b)/2 < -f := by
  constructor
  · linarith
  have hs5 : 5*s ≤ b := by linarith only [hs,hb]
  constructor
  · linarith
  · linarith only [hs5,hc,hf,hh]

theorem cofactor_second_interval (hb : b = x+y) (hxy : x ≤ y)
    (hp : p ≤ 0.5) (he : 0 < e) (ht : 0 ≤ t)
    (hu : 0 < 2*x+e+2*p-1.5) :
    (∃ j : ℝ, 0 ≤ j ∧ j < e ∧ 2*b+e+t-1 < j ∧ j < b+p+e-1)
    ↔ b+t < p := by
  constructor
  · rintro ⟨j, _, _, _, _⟩
    linarith
  · intro h
    by_cases hz : 2*b+e+t-1 < 0
    · exact ⟨0, le_rfl, he, hz, by linarith⟩
    · refine ⟨((2*b+e+t-1)+(b+p+e-1))/2, ?_, ?_, ?_, ?_⟩ <;> linarith

theorem cofactor_joint_end (hb : b = x+y) :
    b+(2*x+e+2*p-1.5) < p ↔ 3*x+y+e+p < 1.5 := by
  constructor <;> intro h <;> linarith

theorem cofactor_endpoints (hp : p ≤ 0.5) (hq : p+e ≤ 0.5625)
    (hx : x ≤ 0.25) (ht : t ≤ 2*x+e+2*p-1.5) :
    x+2*p-2*t-1 ≥ 0.125 ∧ t ≤ 0.0625 ∧ p-t ≥ 0.4375 ∧
      x+e+t-0.5+(x+2*p-2*t-1) = 2*x+e+2*p-1.5-t := by
  repeat' apply And.intro
  all_goals linarith

theorem cofactor_forward (hx : 0.13938 ≤ x) (hx' : x ≤ 0.25)
    (hp : p ≤ 0.5) (he : e ≤ 0.0625) (hq : 0.529 ≤ p+e)
    (ht : 0 ≤ t) (ht' : t ≤ 0.07) :
    0.00688 ≤ x-t-e ∧ 0.3965 ≤ p-t ∧ 2*(p-t) ≤ 1 ∧
    0.06488 ≤ x+(p+e)+p-t-1 ∧ x+p+e-1 ≤ -0.1875 ∧
    -1+7/64+1/4+2*x+t+e ≤ -0.008125 := by
  repeat' apply And.intro
  all_goals linarith

theorem cofactor_corner (hord : 3*y+x ≤ 1) (hq : p+e ≤ 0.5625)
    (hbad : 1.5 ≤ 3*x+y+p+e) : 0.2265625 ≤ x := by
  linarith

end GoldbachCollab.MajorBridge
end
