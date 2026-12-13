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

theorem sdc_discriminant (D b d k l Q t m n r f w i j u v : ℤ)
    (hq : Q=r*i) (ht : t=f*j) (hl : l=w*v)
    (he : D*b*d=k*n) (hm : m=n*u) (hk : D*k=r*f*w) :
    Q*t*l*m = (D*b)*(D*d)*(i*j*v*u) := by
  rw [hq,ht,hl,hm]
  calc
    _ = (D*k)*n*(i*j*v*u) := by rw [hk]; ring
    _ = _ := by linear_combination -D*(i*j*v*u)*he

theorem sdc_scales (D b d r t : ℝ)
    (hd : 0 < D) (hb : 0 < b) (hc : 0 < d) (hr : 0 < r) (ht : 0 < t) :
    let C := D*d
    let a := (D*b)*C/(r*t)
    1/(b*a) = (r*t/(D*b*d))/(D*b) ∧ a/C = D*b/(r*t) := by
  dsimp
  constructor <;> field_simp

theorem sdc_collision (r t B : ℝ) (hr : 1 ≤ r) (ht : 0 < t) (hb : 1 ≤ B) :
    B/(r*t)/B^2 ≤ 1/t := by
  have hrp : 0 < r := by linarith
  have hbp : 0 < B := by linarith
  field_simp
  nlinarith

theorem sdc_gcd (T U C k p X r : ℝ) (hu : 0 ≤ U)
    (hk : 0 ≤ k) (hp : 0 < p) (hx : 0 ≤ X)
    (h1 : C*U ≤ T) (h2 : k*T ≤ p*X) (h3 : r ≤ k*C/p) :
    U*r*X ≤ X^2 := by
  have h4 : U*r ≤ X := by
    apply le_trans (mul_le_mul_of_nonneg_left h3 hu)
    rw [← mul_div_assoc,div_le_iff₀ hp]
    nlinarith [mul_le_mul_of_nonneg_left h1 hk]
  nlinarith

theorem sdc_resonance (C a : ℝ) (hc : 0 < C) (ha : 0 < a) (h : a ≤ C^2) :
    1/(C*Real.sqrt a) ≤ 1/a := by
  apply one_div_le_one_div_of_le ha
  have hl : Real.sqrt a ≤ C := Real.sqrt_le_iff.mpr ⟨hc.le,h⟩
  nlinarith [Real.sq_sqrt ha.le, mul_le_mul_of_nonneg_right hl (Real.sqrt_nonneg a)]

#print axioms sdc_discriminant
#print axioms sdc_scales
#print axioms sdc_collision
#print axioms sdc_gcd
#print axioms sdc_resonance

end GoldbachCollab.MajorBridge
end
