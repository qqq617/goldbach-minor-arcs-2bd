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


/-! Finite identities and exponent bounds for notes 361–363. -/

theorem two_original_reduction {s d p g a r u x : ℤ}
    (hs : s=d*g*p) (hu : u=d*a) (hx : x=g*r) :
    u*x*p=s*a*r := by
  rw [hu, hx, hs]
  ring

theorem dual_pair_quotient {D u r v g g₀ g₁ d a k w : ℤ}
    (hg : g=g₀*g₁) (hD : D=g₀*d) (hu : u=g₁*a)
    (hr : v*r=g*w*k) :
    D*u=g*(d*a) ∧ v*r=g₀*g₁*w*k := by
  rw [hr, hg, hD, hu]
  constructor <;> ring

theorem dual_collision {a a' D k x y : ℤ}
    (hx : a*D ≡ x [ZMOD k]) (hy : a'*D ≡ x [ZMOD k])
    (hD : D*y ≡ 1 [ZMOD k]) : a ≡ a' [ZMOD k] := by
  have hh := (hx.trans hy.symm).mul_right y
  rw [mul_assoc, mul_assoc] at hh
  simpa using ((hD.mul_left a).symm.trans hh).trans (hD.mul_left a')

theorem dual_pair_mass (a b x y u : ℝ)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hh : b*y ≤ u) :
    min a b * (x*y) ≤ x*u := by
  calc
    _ ≤ b * (x*y) := mul_le_mul_of_nonneg_right (min_le_right a b) (by positivity)
    _ = x*(b*y) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left hh hx

theorem dual_large_common {r u : ℝ} (hr : r ≤ 6/17) (hu : 4/17 ≤ u) :
    2*r ≤ 3*u := by linarith

theorem dual_small_common {r u : ℝ} (hr : r ≤ 6/17) (hu : u ≤ 4/17) :
    5*r+u ≤ 2 := by linarith

theorem dual_short_length {r t : ℝ} (hr : r ≤ 6/17) (ht : t ≤ 1/2) :
    2*r+2*t ≤ 2 ∧ 4*r+t ≤ 2 := by constructor <;> linarith

theorem dual_short_constant {r v : ℝ} (hr : r ≤ 6/17) :
    (7/34 ≤ v → 4*r ≤ 1+2*v) ∧ (v ≤ 7/34 → v+2*r ≤ 1) := by
  constructor <;> intro <;> linarith

theorem dual_local_cost {a c c' e : ℝ}
    (hc : a+1 ≤ c) (he : e ≤ 2) (hc' : c' ≤ max c (2*a)) (ha : 1 ≤ a) :
    7/32*e+c'-c ≤ a := by
  rcases max_choice c (2*a) with h|h <;> linarith

theorem dual_pole_multiple {d k v : ℕ} (hd : d ∣ k) (hv : v ∣ k) :
    Nat.lcm d v ∣ k := Nat.lcm_dvd hd hv

theorem dual_pole_reduction (d v : ℕ) :
    d^2*v^2=(Nat.gcd d v)^2*(Nat.lcm d v)^2 := by
  rw [← mul_pow, ← Nat.gcd_mul_lcm d v, mul_pow]

theorem dual_pole_divisors {a c d : ℕ}
    (h : Nat.Coprime a c) (ha : a ∣ d) (hc : c ∣ d) : a*c ∣ d :=
  h.mul_dvd_of_dvd_of_dvd ha hc

theorem dual_pole_kernel {w l z Y P : ℝ}
    (hp : P*w*z=Y^2) (hl : l ≤ w) (hz : 0 ≤ z) (hP : 0 ≤ P) :
    P*l*z ≤ Y^2 := by
  rw [← hp]
  exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hl hP) hz

end GoldbachCollab.MajorBridge
end
