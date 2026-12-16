import PrimeRankThreeGram
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

open Finset
namespace GoldbachCollab.TripleCenteredHyperbola
open GoldbachCollab.DoubleCompletionProjection
open GoldbachCollab.PrimeRankThreeGram

variable {p : ℕ} [Fact p.Prime]
private noncomputable abbrev ep := (ZMod.stdAddChar (N := p))

noncomputable def ram (a : ZMod p) : ℂ :=
  ∑ x, if x=0 then 0 else ep (a*x)

private theorem sum_ep (a : ZMod p) :
    (∑ x, ep (a*x)) = (if a=0 then (p:ℂ) else 0) := by
  simp_rw [mul_comm a]
  rw [AddChar.sum_mulShift _ (ZMod.isPrimitive_stdAddChar p),ZMod.card]
  split_ifs <;> simp

theorem ram_formula (a : ZMod p) : ram a = (if a=0 then (p:ℂ) else 0)-1 := by
  classical
  have h (x : ZMod p) : (if x=0 then 0 else ep (a*x)) =
      ep (a*x) - (if x=0 then 1 else 0) := by
    split <;> simp_all
  simp only [ram,h,sum_sub_distrib,sum_ite_eq',mem_univ,ite_true,sum_ep]

noncomputable def hyperbola (mu x y : ZMod p) : ℂ :=
  if x=0 ∨ y=0 then 0 else if x*y=mu then 1 else 0

noncomputable def unitRect (x y : ZMod p) : ℂ :=
  if x=0 ∨ y=0 then 0 else 1

noncomputable def centeredCurve (mu x y : ZMod p) : ℂ :=
  hyperbola mu x y - ((p:ℂ)-1)⁻¹*unitRect x y

noncomputable def primitiveK2Table (mu h n : ZMod p) : ℂ :=
  if h=0 ∨ n=0 then 0 else K2 (mu*h*n)-((p:ℂ)-1)⁻¹

theorem transform_rect (h n : ZMod p) :
    freq unitRect h n = ram h * ram n := by
  classical
  unfold freq ram
  simp only [sum_mul,mul_sum]
  conv_rhs => rw [sum_comm]
  apply sum_congr rfl
  intro v _
  apply sum_congr rfl
  intro w _
  by_cases hv : v=0 <;> by_cases hw : w=0 <;> simp [unitRect,hv,hw]

/-- The uncentered unit hyperbola is first parameterized by one unit. -/
theorem transform_curve (mu h n : ZMod p) (hmu : mu≠0) :
    freq (hyperbola mu) h n =
      ∑ x, if x=0 then 0 else ep (h*x+n*(mu/x)) := by
  classical
  unfold freq
  apply sum_congr rfl
  intro x _
  by_cases hx : x=0
  · simp [hx,hyperbola]
  have ht (y : ZMod p) :
      ep (h*x)*ep (n*y)*hyperbola mu x y =
        if y=mu/x then ep (h*x+n*(mu/x)) else 0 := by
    by_cases he : y=mu/x
    · subst y
      have hn : mu/x ≠ 0 := div_ne_zero hmu hx
      have hm : x*(mu/x)=mu := by field_simp
      simp [hyperbola,hx,hn,hm,AddChar.map_add_eq_mul]
    · have hm : x*y≠mu := by
        intro H
        apply he
        rw [eq_div_iff hx,mul_comm]
        exact H
      rw [ite_eq_right he]
      by_cases hy : y=0 <;> simp [hyperbola,hx,hy,hm]
  simp_rw [ht]
  simp [hx]

private theorem q_sub_one_nonzero : (p:ℂ)-1 ≠ 0 := by
  have hp : (p:ℕ) ≠ 1 := (Fact.out : p.Prime).ne_one
  exact sub_ne_zero.mpr (by exact_mod_cast hp)

private theorem curve_zero_left (mu n : ZMod p) (hmu : mu ≠ 0) :
    (∑ x, if x=0 then 0 else ep (0*x+n*(mu/x))) = ram n := by
  unfold ram
  rw [← Equiv.sum_comp ((Equiv.inv (ZMod p)).trans (Equiv.mulLeft₀ mu hmu))
    (fun x : ZMod p => if x=0 then 0 else ep (n*x))]
  apply sum_congr rfl
  intro x _
  change (if x=0 then 0 else ep (0*x+n*(mu/x))) =
    if mu*x⁻¹=0 then 0 else ep (n*(mu*x⁻¹))
  by_cases hx : x=0 <;> simp [hx,div_eq_mul_inv,hmu]

private theorem curve_units (mu h n : ZMod p) (hh : h≠0) :
    (∑ x, if x=0 then 0 else ep (h*x+n*(mu/x))) = K2 (mu*h*n) := by
  unfold K2
  rw [← Equiv.sum_comp (Equiv.mulLeft₀ h hh)
    (fun x : ZMod p => if x=0 then 0 else ep (x+mu*h*n*x⁻¹))]
  apply sum_congr rfl
  intro x _
  change (if x=0 then 0 else ep (h*x+n*(mu/x))) =
    if h*x=0 then 0 else ep (h*x+mu*h*n*(h*x)⁻¹)
  by_cases hx : x=0
  · simp [hx]
  rw [ite_eq_right hx,ite_eq_right (mul_ne_zero hh hx)]
  congr 1
  field_simp

/-- Inverse finite identity, with plus phases: the common sign changes
cancel in the equation x*y=μ. All unit holes remain exact. -/
theorem transform_centeredCurve (mu h n : ZMod p) (hmu : mu≠0) :
    freq (centeredCurve mu) h n = primitiveK2Table mu h n := by
  have hsplit :
      freq (centeredCurve mu) h n =
        freq (hyperbola mu) h n - ((p:ℂ)-1)⁻¹*freq unitRect h n := by
    unfold freq centeredCurve
    simp only [mul_sub,sum_sub_distrib]
    refine congrArg (fun z : ℂ => (∑ x, ∑ y, ep (h*x)*ep (n*y)*hyperbola mu x y)-z) ?_
    simp only [mul_sum]
    apply sum_congr rfl
    intro x _
    apply sum_congr rfl
    intro y _
    ring
  rw [hsplit,transform_rect h n,transform_curve mu h n hmu]
  by_cases hh : h=0
  · subst h
    rw [curve_zero_left _ _ hmu,ram_formula 0,ite_eq_left rfl]
    simp only [primitiveK2Table,eq_self,true_or,ite_true]
    rw [← mul_assoc,inv_mul_cancel₀ (q_sub_one_nonzero (p:=p)),one_mul,sub_self]
  by_cases hn : n=0
  · subst n
    have hr : (∑ x, if x=0 then 0 else ep (h*x+0*(mu/x))) = ram h := by simp [ram]
    rw [hr,ram_formula 0,ite_eq_left rfl]
    simp only [primitiveK2Table,eq_self,or_true,ite_true]
    calc
      _ = ram h - (((p:ℂ)-1)⁻¹*((p:ℂ)-1))*ram h := by ring
      _ = _ := by rw [inv_mul_cancel₀ (q_sub_one_nonzero (p:=p)),one_mul,sub_self]
  rw [curve_units _ _ _ hh]
  simp [ram_formula,hh,hn,primitiveK2Table]

private theorem fourier_involution (f : ZMod p → ℂ) (a : ZMod p) :
    Fourier (Fourier f) a = (p:ℂ)*f (-a) := by
  classical
  unfold Fourier
  simp only [sum_mul]
  rw [sum_comm]
  have he (y : ZMod p) :
      (∑ x : ZMod p, ep (x*y)*ep (a*x)) =
        if y = -a then (p:ℂ) else 0 := by
    calc
      _ = ∑ x : ZMod p, ep ((y+a)*x) := by
        apply sum_congr rfl
        intro x _
        rw [← AddChar.map_add_eq_mul]
        congr 1
        ring
      _ = _ := by simp only [sum_ep, add_eq_zero_iff_eq_neg]
  simp only [mul_assoc,← mul_sum,he,mul_ite,mul_zero,sum_ite_eq',mem_univ,ite_true]
  rw [mul_comm]

private theorem fourier_flip (f : ZMod p → ZMod p → ℂ) (a b : ZMod p) :
    Fourier (fun x => Fourier (f x) b) a =
      Fourier (fun y => Fourier (fun x => f x y) a) b := by
  unfold Fourier
  simp only [sum_mul]
  rw [sum_comm]
  apply sum_congr rfl
  intro y _
  apply sum_congr rfl
  intro x _
  ring

private theorem fourier_mul_left (f : ZMod p → ℂ) (a : ZMod p) (c : ℂ) :
    Fourier (fun x => c*f x) a = c*Fourier f a := by
  unfold Fourier
  simp only [mul_assoc,mul_sum]

private theorem freq_nested (f : ZMod p → ZMod p → ℂ) (h n : ZMod p) :
    freq f h n = Fourier (fun x => Fourier (f x) n) h := by
  unfold freq Fourier
  simp only [sum_mul]
  apply sum_congr rfl
  intro x _
  apply sum_congr rfl
  intro y _
  ring

/-- No normalization in either transform; the two axes supply p². -/
theorem freq_involution (f : ZMod p → ZMod p → ℂ) (a b : ZMod p) :
    freq (freq f) a b = (p:ℂ)^2*f (-a) (-b) := by
  have hin (h : ZMod p) :
      Fourier (fun n => freq f h n) b =
        (p:ℂ)*Fourier (fun x => f x (-b)) h := by
    simp_rw [freq_nested]
    rw [fourier_flip]
    simp_rw [fourier_involution]
    rw [fourier_mul_left]
  rw [freq_nested]
  simp_rw [hin]
  rw [fourier_mul_left,fourier_involution]
  ring

/-- Equation (1) of the triple-centered physical handoff. In particular,
the transform has exact holes on both additive axes. -/
theorem transform_primitiveK2Table (mu a b : ZMod p) (hmu : mu≠0) :
    freq (primitiveK2Table mu) a b = (p:ℂ)^2 * centeredCurve mu a b := by
  have h : freq (centeredCurve mu) = primitiveK2Table mu :=
    funext fun h => funext fun n => transform_centeredCurve mu h n hmu
  rw [← h, freq_involution]
  simp [centeredCurve,hyperbola,unitRect]

/-- The global CRT arguments a=-v*q, b=-w*q, μ=A/x*q² yield x*v*w=A
without changing the sign. In particular the invertible CRT factors
cancel locally, not after the centered product. -/
theorem local_crt_resonance (A x q v w : ZMod p) (hx : x≠0) (hq : q≠0) :
    (-v*q)*(-w*q)=(A/x)*q^2 ↔ x*v*w=A := by
  have h : (-v*q)*(-w*q)=v*w*q^2 := by ring
  rw [h,mul_left_inj' (pow_ne_zero 2 hq),eq_div_iff hx]
  have h' : v*w*x=x*v*w := by ring
  rw [h']

/-- The literal box in the paper handoff, with the factor p² outside. -/
theorem transform_formula (mu a b : ZMod p) (hmu : mu≠0) :
    freq (primitiveK2Table mu) a b =
      (p:ℂ)^2 * (if a=0 ∨ b=0 then 0 else
        (if a*b=mu then (1:ℂ) else 0)-((p:ℂ)-1)⁻¹) := by
  rw [transform_primitiveK2Table mu a b hmu]
  by_cases ha : a=0 <;> by_cases hb : b=0 <;> simp [centeredCurve,hyperbola,unitRect,ha,hb]

/-- After the finite chart u=g*v and r=w, the right side is x*u*r=A*g.
The proof is generic, hence is valid both locally and on the full
composite modulus if g is a unit. -/
theorem physical_rescale {R : Type*} [CommRing R] (A x v w u r : R)
    (g : Rˣ) (hu : u=(g:R)*v) (hr : r=w) :
    x*v*w=A ↔ x*u*r=A*(g:R) := by
  rw [hu,hr]
  have h : x*((g:R)*v)*w=(x*v*w)*(g:R) := by ring
  rw [h]
  exact ⟨fun h => congrArg (fun z : R => z*(g:R)) h,
    fun h => (Units.isUnit g).mul_right_cancel h⟩

#print axioms ram_formula
#print axioms transform_curve
#print axioms transform_centeredCurve
#print axioms freq_involution
#print axioms transform_primitiveK2Table
#print axioms local_crt_resonance
#print axioms transform_formula
#print axioms physical_rescale

end GoldbachCollab.TripleCenteredHyperbola
