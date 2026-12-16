import TwistedRankThreeGram
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

open Finset
open scoped ComplexConjugate
namespace GoldbachCollab.PinnedRankTwoGram
open GoldbachCollab.PrimeRankThreeGram
open GoldbachCollab.TwistedRankThreeGram

variable {p : ℕ} [Fact p.Prime]
private noncomputable abbrev ep := (ZMod.stdAddChar (N := p))

private noncomputable def recip (x : ZMod p) : ℂ :=
  if x=0 then 0 else ep x⁻¹

private theorem k2_transform (x : ZMod p) : K2 x = Fourier recip x :=
  K2_transform x

private theorem conj_ep (x : ZMod p) : conj (ep x) = ep (-x) := by
  have hp : 0 < ringChar (ZMod p) := by
    rw [ZMod.ringChar_zmod_n]
    exact (Fact.out : p.Prime).pos
  rw [AddChar.starComp_apply hp x,AddChar.inv_apply]

/-- Independently pinned right coordinates give this one-axis transform,
not a correlation with an additional free reciprocal Fourier variable. -/
theorem pinned_nonzero_twist (alpha beta omega : ZMod p)
    (ha : alpha≠0) (hb : beta≠0) (hw : omega≠0) :
    (∑ m, (ep (omega*m)*K2 (alpha*m))*conj (K2 (beta*m))) =
      (p:ℂ)*(ep (-(alpha+beta)/omega)*K2 (alpha*beta/omega^2)-1) := by
  classical
  simp_rw [k2_transform]
  have h := twisted_fourier_gram recip recip alpha beta 0 0 omega hb
  simp only [zero_mul,add_zero,sub_zero,AddChar.map_zero_eq_one,mul_one] at h
  rw [h,← k2_transform (alpha*beta/omega^2)]
  congr 1
  rw [← Equiv.sum_comp (Equiv.inv (ZMod p))
    (fun x => recip x * conj (recip ((alpha*x+omega)/beta)))]
  have horig (u : ZMod p) :
      recip u⁻¹ * conj (recip ((alpha*u⁻¹+omega)/beta)) =
        if u=0 ∨ alpha+omega*u=0 then 0 else ep (u-beta*u/(alpha+omega*u)) := by
    by_cases hu : u=0
    · simp [hu,recip]
    have hf : (alpha*u⁻¹+omega)/beta = (alpha+omega*u)/(beta*u) := by field_simp
    rw [hf]
    have he : (alpha+omega*u)/(beta*u)=0 ↔ alpha+omega*u=0 := by
      simp [div_eq_zero_iff,mul_ne_zero hb hu]
    simp only [recip,inv_eq_zero,hu,ite_false,inv_inv,he,false_or]
    split
    · simp
    · rw [conj_ep,← AddChar.map_add_eq_mul,inv_div,sub_eq_add_neg]
  change (∑ u : ZMod p, recip u⁻¹ * conj (recip ((alpha*u⁻¹+omega)/beta))) = _
  simp_rw [horig]
  rw [← Equiv.sum_comp (Equiv.addRight (-(alpha/omega)))
    (fun u : ZMod p => if u=0 ∨ alpha+omega*u=0 then 0 else ep (u-beta*u/(alpha+omega*u)))]
  let c := -(alpha+beta)/omega
  let t := alpha*beta/omega^2
  let r := alpha/omega
  have hr : r≠0 := div_ne_zero ha hw
  have hphase (z : ZMod p) (hz : z≠0) :
      (z-r)-beta*(z-r)/(alpha+omega*(z-r)) = c+(z+t*z⁻¹) := by
    have hden : alpha+omega*(z-r)=omega*z := by
      dsimp [r]
      field_simp
      ring
    rw [hden]
    dsimp [r,c,t]
    field_simp
    ring
  have hpoint : c+(r+t*r⁻¹)=0 := by
    dsimp [c,t,r]
    field_simp
    ring
  have hterm (z : ZMod p) :
      (if z-r=0 ∨ alpha+omega*(z-r)=0 then 0 else ep ((z-r)-beta*(z-r)/(alpha+omega*(z-r)))) =
        ep c * (if z=0 then 0 else ep (z+t*z⁻¹)) - (if z=r then 1 else 0) := by
    have hden : alpha+omega*(z-r)=omega*z := by
      dsimp [r]
      field_simp
      ring
    by_cases hz : z=0
    · rw [hden]
      simp [hz,Ne.symm hr]
    by_cases he : z=r
    · subst z
      simp only [sub_self,true_or,ite_true,hr,ite_false]
      rw [← AddChar.map_add_eq_mul,hpoint,AddChar.map_zero_eq_one,sub_self]
    · have hbad : ¬(z-r=0 ∨ alpha+omega*(z-r)=0) := by
        simp [sub_eq_zero,he,hden,mul_ne_zero hw hz]
      rw [ite_eq_right hbad,hphase z hz,AddChar.map_add_eq_mul,ite_eq_right hz,ite_eq_right he,sub_zero]
  have hh (z : ZMod p) : Equiv.addRight (-(alpha/omega)) z = z-r :=
    (sub_eq_add_neg z r).symm
  simp_rw [hh]
  change (∑ z : ZMod p, if z-r=0 ∨ alpha+omega*(z-r)=0 then 0 else
      ep ((z-r)-beta*(z-r)/(alpha+omega*(z-r)))) = ep c*K2 t-1
  simp only [hterm,sum_sub_distrib,← mul_sum,sum_ite_eq',mem_univ,ite_true,K2]

/-- The zero additive twist, over all m rather than only the unit group. -/
theorem pinned_zero_twist (alpha beta : ZMod p) (ha : alpha≠0) (hb : beta≠0) :
    (∑ m, K2 (alpha*m)*conj (K2 (beta*m))) =
      (p:ℂ)^2*(if alpha=beta then 1 else 0)-(p:ℂ) := by
  classical
  let lambda := beta/alpha
  let F := fun x : ZMod p => K2 x*conj (K2 (lambda*x))
  have hscale (m : ZMod p) : beta*m=lambda*(alpha*m) := by
    dsimp [lambda]
    field_simp
  have hs : (∑ m, K2 (alpha*m)*conj (K2 (beta*m))) = ∑ x, F x := by
    rw [← Equiv.sum_comp (Equiv.mulLeft₀ alpha ha) F]
    apply sum_congr rfl
    intro m _
    change _ = K2 (alpha*m)*conj (K2 (lambda*(alpha*m)))
    rw [hscale]
  have hp (x : ZMod p) : F x =
      (if x=0 then 0 else F x) + (if x=0 then 1 else 0) := by
    by_cases hx : x=0
    · simp [hx,F,K2_zero]
    · simp [hx]
  rw [hs]
  have hsum : (∑ x, F x) =
      ∑ x : ZMod p, ((if x=0 then 0 else F x) + (if x=0 then 1 else 0)) :=
    sum_congr rfl fun x _ => hp x
  rw [hsum]
  simp only [sum_add_distrib,sum_ite_eq',mem_univ,ite_true]
  change
    (∑ x, if x=0 then 0 else K2 x*conj (K2 (lambda*x)))+1 =
      (p:ℂ)^2*(if alpha=beta then 1 else 0)-(p:ℂ)
  rw [K2_mixed lambda (div_ne_zero hb ha)]
  have hl : (lambda=1) ↔ alpha=beta := by
    dsimp [lambda]
    rw [div_eq_iff ha,one_mul, eq_comm]
  simp only [hl,sub_add_cancel]

private theorem sum_ep (a : ZMod p) :
    (∑ x, ep (x*a)) = (if a=0 then (p:ℂ) else 0) := by
  rw [AddChar.sum_mulShift _ (ZMod.isPrimitive_stdAddChar p),ZMod.card]
  split_ifs <;> simp

/-- The single-input transform used when just one pinned coordinate is
the principal correction at w=0. -/
theorem single_complete (c omega : ZMod p) (hc : c≠0) :
    (∑ m, ep (omega*m)*K2 (c*m)) =
      if omega=0 then 0 else (p:ℂ)*ep (-c/omega) := by
  classical
  simp only [k2_transform,Fourier,mul_sum]
  rw [sum_comm]
  have h (x : ZMod p) :
      (∑ m, ep (omega*m)*(recip x*ep (c*m*x))) =
        recip x*(if x = -omega/c then (p:ℂ) else 0) := by
    calc
      _ = recip x * ∑ m, ep (m*(c*x+omega)) := by
        rw [mul_sum]
        apply sum_congr rfl
        intro m _
        have hphase : omega*m+c*m*x=m*(c*x+omega) := by ring
        rw [← hphase,AddChar.map_add_eq_mul]
        ring
      _ = _ := by
        have he : c*x+omega=0 ↔ x = -omega/c := by
          rw [eq_div_iff hc]
          constructor
          · intro H
            linear_combination H
          · intro H
            linear_combination H
        rw [sum_ep]
        simp only [he]
  simp_rw [h]
  simp only [mul_ite,mul_zero,sum_ite_eq',mem_univ,ite_true]
  by_cases hw : omega=0
  · simp [hw,recip]
  have hx : -omega/c≠0 := div_ne_zero (neg_ne_zero.mpr hw) hc
  have hi : (-omega/c)⁻¹ = -c/omega := by rw [neg_div,inv_neg,inv_div,neg_div]
  simp [hw,recip,hx,hi,mul_comm]

noncomputable def principal : ℂ := ((p:ℂ)-1)⁻¹

/-- The right coordinate is its w=0 principal value, not a rank-two
trace at a fabricated inverse. -/
theorem right_principal (alpha omega : ZMod p) (ha : alpha≠0) :
    (∑ m, (ep (omega*m)*K2 (alpha*m))*conj (principal (p:=p))) =
      principal (p:=p) * (if omega=0 then 0 else (p:ℂ)*ep (-alpha/omega)) := by
  have hc : conj (principal (p:=p)) = principal (p:=p) := by
    unfold principal
    simp
  rw [hc, ← sum_mul, single_complete alpha omega ha, mul_comm]

/-- The other missing-coordinate correction is the conjugate of the same
single transform with the additive frequency reversed. -/
theorem left_principal (beta omega : ZMod p) (hb : beta≠0) :
    (∑ m, (ep (omega*m)*principal (p:=p))*conj (K2 (beta*m))) =
      principal (p:=p) * conj (if omega=0 then 0 else (p:ℂ)*ep (beta/omega)) := by
  have h (m : ZMod p) :
      (ep (omega*m)*principal (p:=p))*conj (K2 (beta*m)) =
        principal (p:=p)*conj (ep ((-omega)*m)*K2 (beta*m)) := by
    rw [map_mul (starRingEnd ℂ) (ep ((-omega)*m)) (K2 (beta*m)),conj_ep,neg_mul,neg_neg]
    ring
  simp_rw [h,← mul_sum,← map_sum,single_complete beta (-omega) hb]
  simp [div_neg,neg_div]

theorem both_principal (omega : ZMod p) :
    (∑ m, (ep (omega*m)*principal (p:=p))*conj (principal (p:=p))) =
      principal (p:=p)^2*(if omega=0 then (p:ℂ) else 0) := by
  have hc : conj (principal (p:=p)) = principal (p:=p) := by
    unfold principal
    simp
  rw [hc, ← sum_mul, ← sum_mul]
  simp_rw [mul_comm omega]
  rw [sum_ep]
  ring

#print axioms pinned_nonzero_twist
#print axioms pinned_zero_twist
#print axioms single_complete
#print axioms right_principal
#print axioms left_principal
#print axioms both_principal

end GoldbachCollab.PinnedRankTwoGram
