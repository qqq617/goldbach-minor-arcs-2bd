import Mathlib.Analysis.SpecialFunctions.Complex.CircleAddChar
import Mathlib.Tactic.Ring

open Finset

namespace GoldbachCollab.FejerOppositeCusp

variable {u : ℕ} [NeZero u]

/-- Residue chart cut out by the determinant of [a,b; Q*c,u]. -/
abbrev CuspLabel (q : (ZMod u)ˣ) :=
  {x : ZMod u × ZMod u // -(q : ZMod u) * x.1 * x.2 = 1}

omit [NeZero u] in
private theorem label_unit (q : (ZMod u)ˣ) (z : CuspLabel q) :
    z.1.1 * (-((q:ZMod u)*z.1.2)) = 1 := by
  linear_combination z.2

/-- A unique label for each unit b, with c=-(Q b)⁻¹. -/
noncomputable def labelEquiv (q : (ZMod u)ˣ) : (ZMod u)ˣ ≃ CuspLabel q where
  toFun b := ⟨((b:ZMod u), -(((q*b)⁻¹:(ZMod u)ˣ):ZMod u)), by
    have h := Units.mul_inv (q*b)
    simp only [Units.val_mul] at h
    change -((q:ZMod u)) * (b:ZMod u) * -(((q*b)⁻¹:(ZMod u)ˣ):ZMod u) = 1
    linear_combination h⟩
  invFun z := Units.mkOfMulEqOne z.1.1 _ (label_unit q z)
  left_inv _ := Units.ext rfl
  right_inv z := by
    apply Subtype.ext
    apply Prod.ext
    · rfl
    · let b : (ZMod u)ˣ := Units.mkOfMulEqOne z.1.1 _ (label_unit q z)
      change -(((q*b)⁻¹:(ZMod u)ˣ):ZMod u) = z.1.2
      apply (Units.isUnit (q*b)).mul_left_cancel
      rw [mul_neg, Units.mul_inv]
      change -(1:ZMod u) = (q:ZMod u)*z.1.1*z.1.2
      linear_combination z.2

/-- A residue label admits an actual determinant-one integral matrix.
No primality or factorization of the lower-right entry is needed. -/
theorem integral_lift (Q : ℕ) (q : (ZMod u)ˣ) (hq : (q:ZMod u)=(Q:ZMod u))
    (z : CuspLabel q) :
    ∃ a b c : ℤ, a*u-(Q:ℤ)*b*c=1 ∧ (b:ZMod u)=z.1.1 ∧ (c:ZMod u)=z.1.2 := by
  let b : ℤ := z.1.1.val
  let c : ℤ := z.1.2.val
  have hb : (b:ZMod u)=z.1.1 := by simp [b]
  have hc : (c:ZMod u)=z.1.2 := by simp [c]
  have hz : (((Q:ℤ)*b*c+1 : ℤ):ZMod u)=0 := by
    rw [Int.cast_add,Int.cast_mul,Int.cast_mul,hb,hc,Int.cast_one,Int.cast_natCast,← hq]
    linear_combination -z.2
  obtain ⟨a,ha⟩ := (ZMod.intCast_zmod_eq_zero_iff_dvd _ u).mp hz
  refine ⟨a,b,c,?_,hb,hc⟩
  linear_combination -ha

/-- Equality of the two residue labels gives precisely the two integer
stabilizer translations. This is the finite double-coset check. -/
theorem integral_lift_same_label (Q : ℕ) (a b c a' b' c' : ℤ)
    (h₁ : a*u-(Q:ℤ)*b*c=1) (h₂ : a'*u-(Q:ℤ)*b'*c'=1)
    (hb : (b:ZMod u)=(b':ZMod u)) (hc : (c':ZMod u)=(c:ZMod u)) :
    ∃ j k : ℤ, b'=b+j*u ∧ c'=c-k*u ∧ a'=a+j*Q*c-k*Q*(b+j*u) := by
  obtain ⟨j,hj⟩ := (ZMod.intCast_eq_intCast_iff_dvd_sub b b' u).mp hb
  obtain ⟨k,hk⟩ := (ZMod.intCast_eq_intCast_iff_dvd_sub c' c u).mp hc
  have e₁ : b'=b+j*u := by linear_combination hj
  have e₂ : c'=c-k*u := by linear_combination -hk
  refine ⟨j,k,e₁,e₂,?_⟩
  have hu : (u:ℤ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne u)
  apply mul_left_cancel₀ hu
  rw [e₁,e₂] at h₂
  linear_combination h₂-h₁

/-- The full finite sum at opposite cusps is the original 586 kernel.
The only unit requirement on the complementary modulus is encoded by q. -/
theorem opposite_cusp_phase (q : (ZMod u)ˣ) (m y : ZMod u) :
    (∑ z : CuspLabel q, ZMod.stdAddChar (m*z.1.1-y*z.1.2)) =
      ∑ x : (ZMod u)ˣ,
        ZMod.stdAddChar (m*((x⁻¹:(ZMod u)ˣ):ZMod u)+y*((q⁻¹:(ZMod u)ˣ):ZMod u)*(x:ZMod u)) := by
  classical
  rw [← Equiv.sum_comp (labelEquiv q) (fun z => ZMod.stdAddChar (m*z.1.1-y*z.1.2))]
  conv_lhs =>
    rw [← Equiv.sum_comp (Equiv.inv ((ZMod u)ˣ))
      (fun b => ZMod.stdAddChar (m*(labelEquiv q b).1.1-y*(labelEquiv q b).1.2))]
  apply sum_congr rfl
  intro x _
  change ZMod.stdAddChar (m*((x⁻¹:(ZMod u)ˣ):ZMod u)-y * -(((q*x⁻¹)⁻¹:(ZMod u)ˣ):ZMod u)) = _
  congr 1
  rw [mul_inv_rev,inv_inv,Units.val_mul]
  ring

omit [NeZero u] in
/-- Every determinant-one integral matrix yields a point of the chart. -/
theorem integral_reduce (Q : ℕ) (q : (ZMod u)ˣ) (hq : (q:ZMod u)=(Q:ZMod u))
    (a b c : ℤ) (h : a*u-(Q:ℤ)*b*c=1) :
    -(q:ZMod u)*(b:ZMod u)*(c:ZMod u)=1 := by
  have he := congrArg (fun x : ℤ => (x:ZMod u)) h
  simp only [Int.cast_sub,Int.cast_mul,Int.cast_one,Int.cast_natCast,
    ZMod.natCast_self,mul_zero,zero_sub] at he
  rw [hq]
  linear_combination he

/-- Specialization at the exact natural parameters of a 586 summand. -/
theorem opposite_cusp_naturalLevel (Q : ℕ) (hc : Q.Coprime u) (m y : ZMod u) :
    let q := ZMod.unitOfCoprime Q hc
    (∑ z : CuspLabel q, ZMod.stdAddChar (m*z.1.1-y*z.1.2)) =
      ∑ x : (ZMod u)ˣ,
        ZMod.stdAddChar (m*((x⁻¹:(ZMod u)ˣ):ZMod u)+y*((Q:ZMod u)⁻¹)*(x:ZMod u)) := by
  dsimp only
  rw [opposite_cusp_phase]
  have hq :
      (((ZMod.unitOfCoprime Q hc)⁻¹:(ZMod u)ˣ):ZMod u) = (Q:ZMod u)⁻¹ := by
    have hU := (ZMod.isUnit_iff_coprime Q u).2 hc
    apply hU.mul_left_cancel
    rw [ZMod.mul_inv_of_unit _ hU]
    exact Units.mul_inv (ZMod.unitOfCoprime Q hc)
  simp_rw [hq]

#print axioms labelEquiv
#print axioms integral_lift
#print axioms integral_lift_same_label
#print axioms opposite_cusp_phase
#print axioms integral_reduce
#print axioms opposite_cusp_naturalLevel
end GoldbachCollab.FejerOppositeCusp
