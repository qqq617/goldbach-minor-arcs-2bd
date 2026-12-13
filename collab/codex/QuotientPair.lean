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


/-! Finite identities and real inequalities for notes 334 and 335. -/

theorem quotient_pair_cross (p r s t h k a b g : ℤ) :
    (g*a*h)*(s*t)-(g*b*k)*(p*r) = g*(a*(s*t)*h-b*(p*r)*k) ∧
    (p*r)*(s*t)=(r*t)*(p*s) := by
  constructor <;> ring

theorem quotient_pair_lift {m a t i w v d : ℤ}
    (hi : a*t*i ≡ 1 [ZMOD m]) (hw : v*d*w ≡ 1 [ZMOD m]) :
    (v*i*(d*t))*(a*w) ≡ 1 [ZMOD m] := by
  calc
    _ = (a*t*i)*(v*d*w) := by ring
    _ ≡ 1*1 [ZMOD m] := hi.mul hw
    _ = 1 := by ring

theorem quotient_pair_poisson {m n i v a t b h k : ℤ}
    (hi : a*t*i ≡ 1 [ZMOD m]) (hb : b ≡ 0 [ZMOD m])
    (he : a*t*h-b*k=v*n) :
    h ≡ i*v*n [ZMOD m] := by
  have hc : a*t*h ≡ v*n [ZMOD m] := by
    rw [← he]
    have hzero : b*k ≡ 0 [ZMOD m] := by simpa using hb.mul_right k
    simpa using (Int.ModEq.refl (n := m) (a*t*h)).sub hzero.symm
  calc
    _ = 1*h := by ring
    _ ≡ a*t*i*h [ZMOD m] := hi.symm.mul_right h
    _ = i*(a*t*h) := by ring
    _ ≡ i*(v*n) [ZMOD m] := hc.mul_left i
    _ = _ := by ring

theorem quotient_pair_two_phases {α : Type*} [CommRing α]
    (a b c d h k i j : α) (hi : a*i=1) (hj : b*j=1) :
    (c*h*i-d*k*j) = (c*b*h-d*a*k)*(i*j) := by
  linear_combination d*k*j*hi - c*h*i*hj

theorem quotient_pair_sparse_volume {α : Type*} (s : Finset α) (u v : α → ℝ)
    {S G H X : ℝ} (hg : 0 < G) (hh : 0 ≤ X)
    (hu : (∑ i ∈ s, u i ^ 2) ≤ S^2/G^2 * X)
    (hv : (∑ i ∈ s, v i ^ 2) ≤ S^2/G * H^2) :
    (∑ i ∈ s, u i * v i) ^ 2 ≤ (S^2/G^2*H)^2 * (G*X) := by
  calc
    _ ≤ (∑ i ∈ s, u i ^ 2) * (∑ i ∈ s, v i ^ 2) :=
      Finset.sum_mul_sq_le_sq_mul_sq s u v
    _ ≤ (S^2/G^2 * X) * (S^2/G * H^2) := mul_le_mul hu hv (by positivity) (by positivity)
    _ = _ := by
      field_simp

theorem quotient_pair_window {x p q e h r f : ℝ}
    (hx : 0.1336 ≤ x) (hx' : x ≤ 0.136) (hp : p ≤ 0.5)
    (hq : 0.555 ≤ q) (he : e ≤ 0.0625) (ht : q=p+e)
    (hh : h=x+p+q-1) (hr : r=2*x-h) (hf : f=x-e) :
    0.1811 ≤ h ∧ h ≤ 0.1985 ∧ 0.0711 ≤ r ∧ r ≤ 0.0885 ∧
    r-x ≤ -0.0475 ∧ 0.0711 ≤ f ∧ f ≤ 0.081 ∧
    (7/32)*(h+2*x)-h ≤ -0.08 ∧ 2*h-p ≤ -0.103 ∧
    (7/64)*h+(57/64)*(r-x) ≤ -0.0205 := by
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem quotient_pair_switch {x y s t n : ℝ}
    (hx : x ≤ s) (hy : y ≤ t) (hs : s=2*n) :
    x+y-3*s+(s-n) ≤ t-s-n ∧ x+y-3*s+(s+n-x) ≤ t-s-n ∧
    x+y-3*s+(2*s-y) ≤ 0 := by
  refine ⟨?_,?_,?_⟩ <;> linarith

theorem quotient_pair_zero_block {z r b : ℝ}
    (hr : 0 ≤ r) (hb : 0 ≤ b) :
    -(7/32)*z-b+min (-r-b) (z+r) ≤ -b := by
  rcases le_total (-r-b) (z+r) with h|h
  · rw [min_eq_left h]
    linarith
  · rw [min_eq_right h]
    linarith

theorem quotient_pair_interpolate {h r x d b : ℝ}
    (hd : d ≤ b) :
    (7/32)*d+min (h-2*b) (r-x) ≤ (7/64)*h+(57/64)*(r-x) := by
  rcases le_total (h-2*b) (r-x) with a|a
  · rw [min_eq_left a]
    linarith
  · rw [min_eq_right a]
    linarith

theorem quotient_pair_tail {x p e q f h g : ℝ}
    (hx' : x ≤ 0.136) (hp : p ≤ 0.5)
    (he : e ≤ 0.0625) (ht : q=p+e)
    (hh : h=x+p+q-1) (hf : f=x-e) (hg : 0 ≤ g) (hg' : g ≤ f) :
    3*x+q-1+7/64-x+(h-x)/2+(7/64)*(f-g) ≤ -0.014 ∧
    3*x+q-1+7/64+g-2*x+h/2+(7/64)*(f-g) ≤ -0.011 := by
  constructor <;> linarith

theorem quotient_pair_diagonal {x p e q f h : ℝ}
    (ht : q=p+e) (hh : h=x+p+q-1) (hf : f=x-e) :
    f+h-2*x=2*p-1 ∧ 2*x+h-p=3*x+q-1 := by
  constructor <;> linarith

theorem quotient_pair_cut {x p e q f g : ℝ}
    (hp : p ≤ 0.5) (ht : q=p+e) (hf : f=x-e) (hg : g ≤ f)
    (hc : 7*x+2*p+e ≤ 1.99995) :
    2*(3*x+q-1)+(7/32)*(f-g)+g+max 0 (0.5+g/2-4*x) ≤ -0.000025 := by
  rcases le_total 0 (0.5+g/2-4*x) with a|a
  · rw [max_eq_right a]
    linarith
  · rw [max_eq_left a]
    linarith

theorem quotient_pair_uniform {x p e : ℝ}
    (hp : p ≤ 0.5) (he : e ≤ 0.0625) (hx : x ≤ 0.13392) :
    7*x+2*p+e ≤ 1.99995 := by
  linarith

theorem quotient_pair_zero_divisor {t s a b h k : ℕ}
    (hc : Nat.Coprime s (a*t)) (he : a*t*h = b*s*k) :
    s ∣ h := by
  apply hc.dvd_of_dvd_mul_left
  rw [he]
  exact ⟨b*k, by ring⟩

theorem quotient_pair_exclusion {t s a b h k : ℕ}
    (hc : Nat.Coprime s (a*t)) (hh : 0 < h) (hs : h < s) :
    a*t*h ≠ b*s*k := by
  intro he
  exact (not_le.mpr hs) (Nat.le_of_dvd hh (quotient_pair_zero_divisor hc he))

theorem quotient_pair_expansion {α β : Type*} (s : Finset α) (t : Finset β)
    (u : α → ℝ) (v : α → β → ℝ) :
    (∑ i ∈ s, (u i * ∑ j ∈ t, v i j)) ^ 2 ≤
       (∑ i ∈ s, u i ^ 2) *
       (∑ i ∈ s, ∑ j ∈ t, ∑ k ∈ t, v i j * v i k) := by
  simp only [← Finset.mul_sum, ← Finset.sum_mul, ← sq]
  exact Finset.sum_mul_sq_le_sq_mul_sq s u (fun i => ∑ j ∈ t, v i j)

theorem quotient_pair_loose_end {x q : ℝ}
    (hx : x ≤ 0.13392) (hq : q ≤ 0.555) :
    -2+7/96+2*q+6*x ≤ -0.0135 := by
  linarith

end GoldbachCollab.MajorBridge
end
