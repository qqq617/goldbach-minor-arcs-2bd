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


/-! Local scale and edge identities in note 429. -/

theorem refrec_shift (D A d u v : ℤ) (h : D ≠ 0) :
    D*u - A*(D*d) = -(D*v) ↔ u+v = A*d := by
  constructor
  · intro he
    apply mul_left_cancel₀ h
    linear_combination he
  · intro he
    linear_combination D*he

theorem refrec_both (D A d u : ℤ) :
    D ∣ A*(D*d)-D*u :=
  dvd_sub (dvd_mul_of_dvd_right (dvd_mul_right D d) A) (dvd_mul_right D u)

theorem refrec_collision (p A d u v : ℕ) (hp : p.Coprime A)
    (hu : p ∣ u) (hv : p ∣ v) (he : u+v=A*d) : p ∣ d := by
  apply hp.dvd_of_dvd_mul_left
  rw [← he]
  exact dvd_add hu hv

theorem refrec_normalize (V D u : ℝ)
    (t s : ℕ) :
    (1/V)^(t+s) * (1/V)^t / (D*u) = 1/u * (1/V)^(2*t) * ((1/V)^s / D) := by
  rw [pow_add,two_mul,pow_add]
  ring

theorem refrec_twist (D d p q : ℝ) (h : 0 < D) (e : 0 < d) :
    (D*p)/(D*d) = p/d ∧ (D*q)/(D*d) = q/d := by
  constructor <;> field_simp

theorem refrec_harmonic (D A d u : ℝ) (hd : 0 < D) (ha : 0 < A) (he : 0 < d) :
    D*u/(A*(D*d))=u/(A*d) := by field_simp

theorem refrec_window (m n X Y L : ℝ) (hl : 0 < L)
    (h : X ≤ n) (h' : n ≤ 2*X) (hn : n ≤ Y) (hm : m ≤ Y)
    (a : Y/L ≤ m) (b : Y/L ≤ n) :
    X/L ≤ m ∧ m ≤ 2*X*L := by
  refine ⟨(div_le_div_of_nonneg_right (h.trans hn) hl.le).trans a, ?_⟩
  exact hm.trans ((div_le_iff₀ hl).mp (b.trans h'))

theorem refrec_moment (V : ℝ) (hv : 0 < V) (M : ℕ) :
    (1/V)^M * V^M = 1 := by rw [← mul_pow,one_div,inv_mul_cancel₀ hv.ne',one_pow]

theorem refrec_cut (C j : ℝ) :
    C*(j+2)+(C+3)*(1-j) = 3*C+3-3*j := by ring

end GoldbachCollab.MajorBridge
end
