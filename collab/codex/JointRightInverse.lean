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


/- Multiplication in the first six identities models Dirichlet convolution,
   with the ring truncated at the ambient bound of the individual column. -/
section
variable {R : Type*} [CommRing R]

theorem jr_geom (u : R) (m : ℕ) :
    (1+u) * (∑ i ∈ range m, (-u)^i) = 1-(-u)^m := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ, mul_add, ih, pow_succ]
    ring

theorem jr_inverse (a c j z u mu : R) (m : ℕ)
    (hz : z = a+j) (hc : c*a = 1) (hu : u = c*j)
    (hm : mu*z = 1) (ht : u^m = 0) :
    mu = c * (∑ i ∈ range m, (-u)^i) := by
  have h1 : z*c = 1+u := by rw [hz, hu, add_mul, mul_comm a, hc, mul_comm j]
  have h2 : (-u)^m = 0 := by rw [neg_pow, ht, mul_zero]
  calc
    mu = mu * ((1+u) * (∑ i ∈ range m, (-u)^i)) := by rw [jr_geom, h2, sub_zero, mul_one]
    _ = (mu*z) * (c * (∑ i ∈ range m, (-u)^i)) := by rw [← h1]; ring
    _ = _ := by rw [hm, one_mul]

theorem jr_log_split (a c z u mu da dz du v : R)
    (hz : z = a*(1+u)) (hc : a*c = 1) (hm : mu*z = 1) (hv : (1+u)*v = 1)
    (hd : dz = da*(1+u)+a*du) :
    mu*dz = c*da+v*du := by
  calc
    mu*dz = mu*((a*c)*da*(1+u)+a*((1+u)*v)*du) := by rw [hc,hv,one_mul,mul_one,hd]
    _ = (mu*z)*(c*da+v*du) := by rw [hz]; ring
    _ = _ := by rw [hm, one_mul]

theorem jr_power_rule (L : R → R) (h : ∀ x y, L (x*y) = L x*y + x*L y)
    (u : R) (n : ℕ) : L (u^(n+1)) = (n+1:R)*u^n*L u := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ u (n+1), h, ih, Nat.cast_succ, pow_succ]
    ring

theorem jr_short_inverse (a c j mu : R) (hc : c*a = 1)
    (hm : mu*(a+j) = 1) (hj : j*j = 0) : c = mu+mu^2*j := by
  have h' : mu*a = 1-mu*j := by rw [mul_add] at hm; exact eq_sub_of_add_eq hm
  calc
    c = c*(mu*a+mu*(mu*a)*j) := by
      have e : mu*a+mu*(mu*a)*j=1 := by
        rw [h']
        linear_combination -(mu^2)*hj
      rw [e, mul_one]
    _ = (c*a)*(mu+mu^2*j) := by ring
    _ = _ := by rw [hc, one_mul]

theorem jr_short_power (mu j : R) (hj : j*j = 0) (n : ℕ) :
    (mu+mu^2*j)^n = mu^n + (n:R)*mu^(n+1)*j := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, ih, Nat.cast_succ, pow_succ mu (n+1), pow_succ mu n]
    linear_combination ((n:R)*mu^n*mu^3)*hj
end

theorem jr_prefix (a g u p : ℝ) (hu : u ≤ a) (hp : p ≤ g) (hc : a < u+p) :
    a < u+p ∧ u+p ≤ a+g := ⟨hc, add_le_add hu hp⟩

theorem jr_rank_b (r g b : ℝ) (hg : 48*g = 1) (hb : b ≤ 1/2)
    (hr : r*g < b) : r < 24 := by
  have e : g=1/48 := by linarith
  rw [e] at hr
  linarith

theorem jr_rank_e (r g e : ℝ) (hg : 48*g = 1) (he : e ≤ 1/16)
    (hr : r*g < e) : r < 3 := by
  have h : g=1/48 := by linarith
  rw [h] at hr
  linarith

theorem jr_double_sign (s : ℤ) :
    -s + 2*s = s ∧ -s+s = 0 := by constructor <;> ring

end GoldbachCollab.MajorBridge
end
