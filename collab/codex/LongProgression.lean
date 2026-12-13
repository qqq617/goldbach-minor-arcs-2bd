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


theorem lp_choose (L J m l : ℝ) (h : J*m ≤ L*l)
    (hL : 0 ≤ L) (hl : 0 ≤ l) : L*J*m*l ≤ (L*l)^2 := by
  have H := mul_le_mul_of_nonneg_left h (mul_nonneg hL hl)
  linarith

theorem lp_gain (L J m l X : ℝ) (h : J*m ≤ L*l)
    (hL : 0 < L) (hJ : 0 < J) (hm : 0 < m) (hl : 0 < l) :
    (X/(L*l))^2 ≤ X^2/(L*J*m*l) := by
  rw [div_pow]
  exact div_le_div_of_nonneg_left (sq_nonneg X)
    (by positivity) (lp_choose L J m l h hL.le hl.le)

theorem lp_weight (R g h X T : ℝ)
    (hR : 0 < R) (hg : 0 < g) (hh : 0 < h) (hT : 0 < T) :
    (1 + X^2*g*h/T)/(g*R*h^2) =
      1/(g*R*h^2) + X^2/(R*h*T) := by
  field_simp

theorem lp_spread (R X S v Y : ℝ)
    (hS : 0 < S) (hv : 0 < v) (hR : 0 < R) (hY : 0 < Y)
    (hx : X = v*R) (hy : Y ≤ X) (hs : X ≤ S) :
    Y/(v*R)*(1+X^2/(S*Y)) ≤ 2 := by
  rw [← hx, mul_add, mul_one]
  have H : 0 < X := hx.symm ▸ mul_pos hv hR
  have he : Y/X*(X^2/(S*Y)) = X/S := by field_simp
  rw [he]
  linarith [div_le_one_of_le₀ hy H.le, div_le_one_of_le₀ hs hS.le]

theorem lp_shift (R v Y S G : ℝ)
    (hS : 0 < S) (hv : 0 < v) (hY : 0 < Y) (hg : 0 < G) :
    Y^2*(v*R)^2*R^2/(v^2*(S*Y))/(S/G) = R^4*Y*G/S^2 := by
  field_simp

theorem lp_nonunit (R X v N : ℝ) (hv : 0 < v) (hn : 0 < N)
    (hx : X = v*R) (hr : R ≤ N) : X/(v*N) ≤ 1 := by
  rw [hx]
  exact (div_le_one (by positivity : 0 < v*N)).2 (mul_le_mul_of_nonneg_left hr hv.le)
end GoldbachCollab.MajorBridge
end
