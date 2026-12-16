import DoubleCompletionProjection
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

open Finset
open scoped ComplexConjugate
namespace GoldbachCollab.PrimeRankThreeGram
variable {p : ℕ} [Fact p.Prime]

private noncomputable abbrev phase := (ZMod.stdAddChar (N := p))

private theorem conj_phase (x : ZMod p) : conj (phase x) = phase (-x) := by
  have hp : 0 < ringChar (ZMod p) := by rw [ZMod.ringChar_zmod_n]; exact (Fact.out : p.Prime).pos
  rw [AddChar.starComp_apply hp x, AddChar.inv_apply]

private theorem sum_phase (k : ZMod p) :
    (∑ x, phase (x*k)) = (if k=0 then (p:ℂ) else 0) := by
  rw [AddChar.sum_mulShift _ (ZMod.isPrimitive_stdAddChar p),ZMod.card]
  split_ifs <;> simp

noncomputable def Fourier (f : ZMod p → ℂ) (u : ZMod p) : ℂ :=
  ∑ x, f x * phase (u*x)

/-- Complete affine Gram: unequal shifts leave a genuine additive twist.
Only the slope in the second argument needs to be nonzero here. -/
theorem affine_fourier_gram (f g : ZMod p → ℂ) (a b c d : ZMod p) (hb : b ≠ 0) :
    (∑ h, Fourier f (a*h+c) * conj (Fourier g (b*h+d))) =
      (p:ℂ) * ∑ x, f x * conj (g ((a/b)*x)) * phase ((c-(a/b)*d)*x) := by
  let term := fun x y h => f x * phase ((a*h+c)*x) *
    (conj (g y)*conj (phase ((b*h+d)*y)))
  have hswap :
      (∑ h, Fourier f (a*h+c) * conj (Fourier g (b*h+d))) =
        ∑ x, ∑ y, ∑ h, term x y h := by
    simp only [Fourier,map_sum,map_mul,sum_mul,mul_sum]
    change (∑ h, ∑ y, ∑ x, term x y h) = _
    calc
      _ = ∑ y, ∑ h, ∑ x, term x y h := sum_comm
      _ = ∑ y, ∑ x, ∑ h, term x y h := sum_congr rfl fun _ _ => sum_comm
      _ = _ := sum_comm

  rw [hswap, mul_sum]
  apply sum_congr rfl
  intro x _
  have hinner (y : ZMod p) :
      (∑ h, term x y h) =
        if y=(a/b)*x then (p:ℂ) * (f x * conj (g y) * phase ((c-(a/b)*d)*x)) else 0 := by
    have ha : a*x-b*y=0 ↔ y=(a/b)*x := by
      rw [sub_eq_zero,div_mul_eq_mul_div,eq_div_iff hb,mul_comm b y]
      exact eq_comm

    calc
      _ = (f x*conj (g y)*phase (c*x-d*y))*(∑ h, phase (h*(a*x-b*y))) := by
        rw [mul_sum]
        apply sum_congr rfl
        intro h _
        unfold term
        rw [conj_phase]
        have E : (a*h+c)*x + -((b*h+d)*y) = c*x-d*y+h*(a*x-b*y) := by ring
        calc
          _ = (f x*conj (g y)) * (phase ((a*h+c)*x)*phase (-((b*h+d)*y))) := by ring
          _ = _ := by
            rw [← AddChar.map_add_eq_mul,E,AddChar.map_add_eq_mul]
            ring
      _ = _ := by
        rw [sum_phase]
        simp only [ha]
        by_cases hy : y=(a/b)*x
        · rw [ite_eq_left hy,ite_eq_left hy,hy]
          have hp : c*x-d*((a/b)*x)=(c-(a/b)*d)*x := by ring
          rw [hp,mul_comm]
        · simp [hy]
  simp_rw [hinner]
  simp

noncomputable def K2 (v : ZMod p) : ℂ :=
  ∑ x, if x=0 then 0 else phase (x+v*x⁻¹)

noncomputable def K3 (k : ZMod p) : ℂ :=
  ∑ x, ∑ y, if x=0 ∨ y=0 then 0 else phase (x+y+(x*y)⁻¹*k)

noncomputable def invK2 (w : ZMod p) : ℂ :=
  if w=0 then 0 else K2 w⁻¹

theorem K3_transform (k : ZMod p) : K3 k = Fourier invK2 k := by
  unfold K3 Fourier invK2 K2
  have he (w : ZMod p) :
      (if w=0 then 0 else ∑ x, if x=0 then 0 else phase (x+w⁻¹*x⁻¹)) * phase (k*w) =
        ∑ x, if w=0 ∨ x=0 then 0 else phase (x+w⁻¹*x⁻¹) * phase (k*w) := by
    by_cases hw : w=0
    · simp [hw]
    · simp only [hw,ite_false,false_or,sum_mul,ite_mul,zero_mul]
  simp_rw [he]
  conv_rhs => rw [sum_comm]
  apply sum_congr rfl
  intro x _
  by_cases hx : x=0
  · simp [hx]
  · rw [← Equiv.sum_comp ((Equiv.mulLeft₀ x hx).trans (Equiv.inv _))
      (fun w : ZMod p => if w=0 ∨ x=0 then 0 else phase (x+w⁻¹*x⁻¹) * phase (k*w))]
    apply sum_congr rfl
    intro y _
    change (if x=0 ∨ y=0 then 0 else phase (x+y+(x*y)⁻¹*k)) =
      if (x*y)⁻¹=0 ∨ x=0 then 0 else phase (x+((x*y)⁻¹)⁻¹*x⁻¹) * phase (k*(x*y)⁻¹)
    simp only [hx, false_or, inv_eq_zero,mul_eq_zero,or_false,inv_inv]
    by_cases hy : y=0
    · simp [hy]
    · rw [ite_eq_right hy,ite_eq_right hy,← AddChar.map_add_eq_mul]
      congr 1
      have hx' : x*y*x⁻¹=y := by
        calc
          _ = x*x⁻¹*y := by ring
          _ = _ := by rw [mul_inv_cancel₀ hx,one_mul]
      rw [hx']
      ring

/-- Complete affine rank-three Gram collapses to a twisted rank-two
correlation. Nonaligned offsets cannot use the untwisted covariance. -/
theorem affine_K3 (a b c d : ZMod p) (ha : a ≠ 0) (hb : b ≠ 0) :
    (∑ h, K3 (a*h+c) * conj (K3 (b*h+d))) =
      (p:ℂ) * ∑ w, if w=0 then 0 else
        K2 w * conj (K2 ((b/a)*w)) * phase ((c-(a/b)*d)*w⁻¹) := by
  simp_rw [K3_transform]
  rw [affine_fourier_gram _ _ a b c d hb]
  congr 1
  rw [← Equiv.sum_comp (Equiv.inv (ZMod p))
    (fun x => invK2 x * conj (invK2 ((a/b)*x)) * phase ((c-(a/b)*d)*x))]
  apply sum_congr rfl
  intro w _
  change invK2 w⁻¹ * conj (invK2 ((a/b)*w⁻¹)) * phase ((c-(a/b)*d)*w⁻¹) = _
  by_cases hw : w=0
  · simp [hw,invK2]
  · have hprod := mul_ne_zero (div_ne_zero ha hb) (inv_ne_zero hw)
    simp only [invK2,inv_ne_zero hw,hprod,hw,ite_false,inv_inv]
    rw [mul_inv_rev,inv_inv,inv_div,mul_comm w]

private noncomputable def invPhase (w : ZMod p) : ℂ :=
  if w=0 then 0 else phase w⁻¹

theorem K2_transform (v : ZMod p) : K2 v = Fourier invPhase v := by
  unfold K2 Fourier invPhase
  rw [← Equiv.sum_comp (Equiv.inv (ZMod p))
    (fun w => (if w=0 then (0:ℂ) else phase w⁻¹)*phase (v*w))]
  apply sum_congr rfl
  intro x _
  change (if x=0 then 0 else phase (x+v*x⁻¹)) =
    (if x⁻¹=0 then 0 else phase (x⁻¹)⁻¹) * phase (v*x⁻¹)
  simp only [inv_eq_zero,inv_inv,AddChar.map_add_eq_mul,ite_mul,zero_mul]

private theorem erase_zero (f : ZMod p → ℂ) :
    (∑ x, if x=0 then 0 else f x) = (∑ x, f x)-f 0 := by
  have hs := sum_erase_add (univ : Finset (ZMod p)) f (a := 0) (mem_univ 0)
  have he : (univ : Finset (ZMod p)).erase 0 = univ.filter (fun x => x≠0) := by ext; simp
  rw [he,sum_filter] at hs
  simp only [ite_not] at hs
  exact (sub_eq_iff_eq_add.mpr hs.symm).symm

theorem K2_zero : K2 (0:ZMod p) = -1 := by
  simp only [K2,zero_mul,add_zero]
  rw [erase_zero,AddChar.map_zero_eq_one]
  have he : (∑ x : ZMod p, phase x) = 0 := by simpa using sum_phase (1:ZMod p)
  rw [he,zero_sub]

theorem K3_zero : K3 (0:ZMod p) = 1 := by
  have hz : (∑ y : ZMod p, if y=0 then (0:ℂ) else phase y) = -1 := by
    simpa [K2] using (K2_zero (p := p))
  have he (x : ZMod p) : (∑ y : ZMod p, if x=0 ∨ y=0 then (0:ℂ) else phase x*phase y) =
      -(if x=0 then 0 else phase x) := by
    by_cases h : x=0
    · simp [h]
    · simp only [h,false_or,ite_false]
      calc
        _ = phase x * ∑ y : ZMod p, if y=0 then (0:ℂ) else phase y := by
          rw [mul_sum]
          apply sum_congr rfl
          intro y _
          by_cases hy : y=0 <;> simp [hy]
        _ = _ := by rw [hz,mul_neg,mul_one]
  unfold K3
  simp only [mul_zero,add_zero,AddChar.map_add_eq_mul]
  simp_rw [he,sum_neg_distrib,hz,neg_neg]

/-- Exact prime rank-two covariance on the multiplicative group. -/
theorem K2_mixed (lambda : ZMod p) (hl : lambda ≠ 0) :
    (∑ w, if w=0 then (0:ℂ) else K2 w*conj (K2 (lambda*w))) =
      (p:ℂ)^2 * (if lambda=1 then 1 else 0) - (p:ℂ)-1 := by
  rw [erase_zero, mul_zero,K2_zero]
  have h := affine_fourier_gram invPhase invPhase (1:ZMod p) lambda 0 0 hl
  simp only [← K2_transform,one_mul,mul_one,one_div,add_zero,zero_mul,mul_zero,sub_zero,AddChar.map_zero_eq_one] at h
  have he (v : ZMod p) :
      invPhase v*conj (invPhase (lambda⁻¹*v)) =
        if v=0 then 0 else phase (v⁻¹*(1-lambda)) := by
    by_cases hv : v=0
    · simp [hv,invPhase]
    · simp only [invPhase,hv,mul_eq_zero,inv_ne_zero hl,false_or,ite_false,
        conj_phase,← AddChar.map_add_eq_mul,mul_inv_rev,inv_inv]
      congr 1
      ring
  simp_rw [he] at h
  rw [← Equiv.sum_comp (Equiv.inv (ZMod p))
    (fun v => if v=0 then (0:ℂ) else phase (v⁻¹*(1-lambda)))] at h
  simp only [Equiv.inv_apply,inv_eq_zero,inv_inv] at h
  rw [erase_zero,zero_mul,AddChar.map_zero_eq_one,sum_phase] at h
  simp only [sub_eq_zero] at h
  rw [h]
  simp only [map_neg,map_one,mul_neg,neg_mul,one_mul,neg_neg]
  by_cases h1 : lambda=1
  · simp [h1]
    ring
  · simp [h1, eq_comm (a := (1:ZMod p))]


/-- Complete unit multiplicative Gram, with the exact (negative) common
off-diagonal. This does not apply to a short h-window. -/
theorem K3_mixed (a b : ZMod p) (ha : a ≠ 0) (hb : b ≠ 0) :
    (∑ h, if h=0 then (0:ℂ) else K3 (a*h)*conj (K3 (b*h))) =
      (p:ℂ)^3*(if a=b then 1 else 0)-(p:ℂ)^2-p-1 := by
  rw [erase_zero,mul_zero,mul_zero,K3_zero,map_one,mul_one]
  have hh := affine_K3 a b 0 0 ha hb
  simp only [mul_zero,zero_mul,add_zero,sub_zero,AddChar.map_zero_eq_one,mul_one] at hh
  rw [hh,K2_mixed _ (div_ne_zero hb ha)]
  have he : b/a=1 ↔ a=b := by rw [div_eq_iff ha,one_mul]; exact eq_comm
  simp only [he]
  ring

open DoubleCompletionProjection

theorem localK_rank_three (k : ZMod p) : localK 1 1 k = K3 k := by
  unfold localK freq K3 localTable
  simp only [one_mul]
  apply sum_congr rfl
  intro x _
  apply sum_congr rfl
  intro y _
  by_cases hx : x=0 ∨ y=0
  · simp [hx]
  · simp only [hx,ite_false,AddChar.map_add_eq_mul]

/-- Mixed products are the matching variable for two full-unit columns
of the completed rank-three local factor. -/
theorem completed_mixed (n n' k k' : ZMod p) (hn : n ≠ 0) (hn' : n' ≠ 0)
    (hk : k ≠ 0) (hk' : k' ≠ 0) :
    (∑ h, if h=0 then (0:ℂ) else localK h n k * conj (localK h n' k')) =
      (p:ℂ)^3*(if n*k=n'*k' then 1 else 0)-(p:ℂ)^2-p-1 := by
  rw [← K3_mixed _ _ (mul_ne_zero hn hk) (mul_ne_zero hn' hk')]
  apply sum_congr rfl
  intro h _
  by_cases he : h=0
  · simp [he]
  · simp only [he,ite_false]
    rw [both_unit _ _ _ he hn,both_unit _ _ _ he hn',localK_rank_three,localK_rank_three,mul_assoc,mul_assoc]
    rw [mul_comm h (n*k),mul_comm h (n'*k')]

/-- CRT-separated complete pairings multiply, including both background
terms. No analogous factorization is claimed for interval cutoffs. -/
theorem tensor_gram {X Y : Type*} [Fintype X] [Fintype Y]
    (f g : X → ℂ) (a b : Y → ℂ) :
    (∑ t : X × Y, (f t.1*a t.2)*conj (g t.1*b t.2)) =
      (∑ x, f x*conj (g x))*(∑ y, a y*conj (b y)) := by
  rw [Fintype.sum_prod_type,sum_mul]
  apply sum_congr rfl
  intro x _
  rw [mul_sum]
  apply sum_congr rfl
  intro y _
  rw [map_mul]
  ring

#print axioms affine_fourier_gram
#print axioms K3_transform
#print axioms affine_K3
#print axioms K2_mixed
#print axioms K3_mixed
#print axioms completed_mixed
#print axioms tensor_gram
end GoldbachCollab.PrimeRankThreeGram
