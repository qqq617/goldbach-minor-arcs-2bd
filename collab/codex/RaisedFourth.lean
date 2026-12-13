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


/-! Finite identities and exponents in notes 338 and 339. -/

theorem raised_small_fraction {p a r i j u v : ℤ}
    (hi : r*i=1+p*u) (hj : p*j=1+r*v) :
    a*r*i + a*p*j - a = p*r*(a*(i*j-u*v)) := by
  have h : (r*i-1)*(p*j-1)=p*r*u*v := by
    rw [hi, hj]
    ring
  linear_combination -a*h

theorem raised_reduced {p k g a D t m r i j u v : ℤ}
    (hg : a*D=g*t) (hr : r=g*k)
    (hi : r*i=1+p*u) (hj : p*j=1+r*v) :
    a*D*m*r*i - a*D*m + g*p*(t*m*j) = p*r*(a*D*m*(i*j-u*v)) ∧
    p*j ≡ 1 [ZMOD k] := by
  constructor
  · have h := raised_small_fraction (a := a*D*m) hi hj
    rw [hg] at h ⊢
    linear_combination h
  · rw [Int.modEq_iff_dvd, hj, hr]
    refine ⟨-g*v, ?_⟩
    ring

theorem raised_unique_denominator {v r r' g w k : ℕ} (hv : v ≠ 0)
    (hr : v*r=g*w*k) (ht : v*r'=g*w*k) : r=r' :=
  Nat.eq_of_mul_eq_mul_left (Nat.pos_of_ne_zero hv) (hr.trans ht.symm)

theorem raised_multiple {w v r : ℕ} (hw : w ≠ 0) (h : w ∣ v*r) :
    w / Nat.gcd w v ∣ r := by
  have hg : 0 < Nat.gcd w v := Nat.gcd_pos_of_pos_left v (Nat.pos_of_ne_zero hw)
  apply (Nat.coprime_div_gcd_div_gcd hg).dvd_of_dvd_mul_left
  apply Nat.dvd_of_mul_dvd_mul_left hg
  rw [Nat.mul_div_cancel' (Nat.gcd_dvd_left w v), ← mul_assoc,
      Nat.mul_div_cancel' (Nat.gcd_dvd_right w v)]
  exact h

theorem raised_prime_power {c a e c' : ℕ} (ha : 0 < a)
    (hc : a < c) (he : e ≤ 2) (ht : c' ≤ max c (2*a)) :
    e+c' ≤ c+2*a := by
  rcases le_total c (2*a) with h|h
  · rw [max_eq_right h] at ht
    omega
  · rw [max_eq_left h] at ht
    omega

theorem raised_matrix {w k b x d : ℤ} (h : x*d*w-k*b=1) :
    x*w*(d*w)-b*(k*w)=w ∧ x*w*d ≡ 1 [ZMOD k] := by
  constructor
  · linear_combination w*h
  · rw [Int.modEq_iff_dvd]
    refine ⟨-b, ?_⟩
    linear_combination -h

theorem raised_collision_budget {w h b v r m l t x : ℝ} (hh : h ≤ w)
    (hw : w+l ≤ m+h) (hb : h ≤ b) (hv : h ≤ v)
    (hr : m ≤ r) (ht : t+v+m ≤ x) :
    w+l-r ≤ b ∧ w+2*l-r+t ≤ x+h-w ∧ w+2*l-r+t ≤ x := by
  constructor
  · linarith
  constructor <;> linarith

theorem raised_fourth_choice {s x y w l : ℝ}
    (hw : w=s/2+2*x) (hy : y ≤ s+x) (hl : l=2*y-s-w) :
    l ≤ s/2 ∧ l+2*x ≤ w := by
  constructor <;> linarith

theorem raised_fourth_direct {w u b x : ℝ} (h : w ≤ 2*u+b+2*x) :
    w-2*u ≤ b+2*x := by
  linarith

theorem raised_fourth_reciprocal {s x w y p b u a o : ℝ}
    (hx : 2*x ≤ s) (hp : p=2*y-w-a)
    (hb : s+b ≤ p) (ho : 0 ≤ o) (ha : -a ≤ o)
    (hu : 2*u+b+2*x ≤ w) :
    2*b+4*x-p ≤ b+2*x ∧
    2*b+4*x+u-y ≤ b+2*x+o ∧ 2*b+4*x+2*u-w ≤ b+2*x := by
  refine ⟨?_,?_,?_⟩ <;> linarith

theorem raised_fourth_poles {s x w y r : ℝ}
    (hw : w=s/2+2*x) (hr : s ≤ 4*r)
    (hy : s+w ≤ 2*y) (hx : x ≤ r+s/4) :
    w-2*r ≤ 2*x ∧ w-y-r ≤ 0 := by
  constructor <;> linarith

theorem raised_fourth_interpolation {ι : Type*} (s : Finset ι)
    (w u v : ι → ℝ) (hw : ∀ i ∈ s, 0 ≤ w i) :
    (∑ i ∈ s, w i * u i ^ 2 * v i ^ 2)^2 ≤
    (∑ i ∈ s, w i * u i ^ 4) * (∑ i ∈ s, w i * v i ^ 4) := by
  have h₁ : ∀ i ∈ s, (Real.sqrt (w i) * u i ^ 2)^2 = w i * u i ^ 4 := by
    intro i hi
    rw [mul_pow, Real.sq_sqrt (hw i hi)]
    ring
  have h₂ : ∀ i ∈ s, (Real.sqrt (w i) * v i ^ 2)^2 = w i * v i ^ 4 := by
    intro i hi
    rw [mul_pow, Real.sq_sqrt (hw i hi)]
    ring
  have h₃ : ∀ i ∈ s, (Real.sqrt (w i) * u i ^ 2)*(Real.sqrt (w i)*v i ^ 2) =
      w i * u i ^ 2 * v i ^ 2 := by
    intro i hi
    rw [mul_mul_mul_comm, ← sq, Real.sq_sqrt (hw i hi)]
    ring
  have h := Finset.sum_mul_sq_le_sq_mul_sq s (fun i => Real.sqrt (w i)*u i ^ 2)
      (fun i => Real.sqrt (w i)*v i ^ 2)
  simpa only [Finset.sum_congr rfl h₁, Finset.sum_congr rfl h₂, Finset.sum_congr rfl h₃] using h

end GoldbachCollab.MajorBridge
end
