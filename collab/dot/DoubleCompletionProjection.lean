
import Mathlib.Algebra.Field.ZMod
import Mathlib.Analysis.SpecialFunctions.Complex.CircleAddChar
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

open Finset
namespace GoldbachCollab.DoubleCompletionProjection
variable {p : ℕ} [Fact p.Prime]

noncomputable def localTable (k x y : ZMod p) : ℂ :=
  if x = 0 ∨ y = 0 then 0 else ZMod.stdAddChar ((x*y)⁻¹*k)

noncomputable def leftAvg (f : ZMod p → ZMod p → ℂ) (y : ZMod p) : ℂ :=
  (∑ x, f x y) / p

noncomputable def rightAvg (f : ZMod p → ZMod p → ℂ) (x : ZMod p) : ℂ :=
  (∑ y, f x y) / p

noncomputable def allAvg (f : ZMod p → ZMod p → ℂ) : ℂ :=
  (∑ y, leftAvg f y) / p

noncomputable def defect (k : ZMod p) : ℂ :=
  (if k=0 then 1 else 0) - (1:ℂ)/p

private theorem full_char (k : ZMod p) :
    (∑ x, ZMod.stdAddChar (x*k)) = (if k=0 then (p:ℂ) else 0) := by
  rw [AddChar.sum_mulShift _ (ZMod.isPrimitive_stdAddChar p),ZMod.card]
  split_ifs <;> simp

private theorem zero_removed (f : ZMod p → ℂ) :
    (∑ x, if x = 0 then 0 else f x) = (∑ x, f x)-f 0 := by
  have hs := sum_erase_add (univ : Finset (ZMod p)) f (a := 0) (mem_univ 0)
  have hh := sub_eq_iff_eq_add.mpr hs.symm
  have he : (univ : Finset (ZMod p)).erase 0 = univ.filter (fun x => x≠0) := by ext; simp
  rw [he,sum_filter] at hh
  simpa only [ite_not] using hh.symm

private theorem pc0 : (p:ℂ) ≠ 0 :=
  Nat.cast_ne_zero.mpr ((Fact.out : p.Prime).ne_zero)

theorem left_sum (k y : ZMod p) (hy : y ≠ 0) :
    (∑ x, localTable k x y) = (if k=0 then (p:ℂ) else 0)-1 := by
  simp only [localTable,hy,or_false]
  rw [zero_removed,zero_mul,inv_zero,zero_mul,AddChar.map_zero_eq_one]
  have he := ((Equiv.mulRight₀ y hy).trans (Equiv.inv (ZMod p))).sum_comp
    (fun x : ZMod p => ZMod.stdAddChar (x*k))
  change (∑ x, ZMod.stdAddChar ((x*y)⁻¹*k)) = _ at he
  rw [he,full_char]

theorem table_symm (k x y : ZMod p) : localTable k x y = localTable k y x := by
  simp only [localTable,mul_comm x y,or_comm]

/-- First complete projection, retaining the surviving unprojected unit
restriction. Normalize by p, not by p−1. -/
theorem left_projection (k y : ZMod p) :
    leftAvg (localTable k) y = if y=0 then 0 else defect k := by
  by_cases hy : y=0
  · simp [leftAvg,localTable,hy]
  rw [ite_eq_right hy,leftAvg,left_sum k y hy,defect,sub_div]
  by_cases hk : k=0
  · simp [hk,pc0 (p := p)]
  · simp [hk]

theorem right_projection (k x : ZMod p) :
    rightAvg (localTable k) x = if x=0 then 0 else defect k := by
  have h (y : ZMod p) : localTable k x y = localTable k y x := table_symm k x y
  simpa only [rightAvg,leftAvg,h] using left_projection k x

/-- Joint projection averages all p² pairs. The extra factor 1−1/p
is the unit-density factor for the second averaged coordinate. -/
theorem double_projection (k : ZMod p) :
    allAvg (localTable k) = (1-(1:ℂ)/p)*defect k := by
  simp only [allAvg,left_projection]
  rw [zero_removed,sum_const,Finset.card_univ,ZMod.card, nsmul_eq_mul]
  field_simp [pc0 (p := p)]

noncomputable def freq (f : ZMod p → ZMod p → ℂ) (h n : ZMod p) : ℂ :=
  ∑ x, ∑ y, ZMod.stdAddChar (h*x) * ZMod.stdAddChar (n*y) * f x y

noncomputable def localK (h n k : ZMod p) : ℂ := freq (localTable k) h n

theorem one_frequency_zero (n k : ZMod p) :
    localK 0 n k =
      ((if k=0 then (p:ℂ) else 0)-1) * ((if n=0 then (p:ℂ) else 0)-1) := by
  unfold localK freq
  simp only [zero_mul,AddChar.map_zero_eq_one,one_mul]
  rw [sum_comm]
  simp_rw [← mul_sum]
  calc
    _ = ((if k=0 then (p:ℂ) else 0)-1) * ∑ y, if y=0 then 0 else ZMod.stdAddChar (n*y) := by
      rw [mul_sum]
      apply sum_congr rfl
      intro y _
      by_cases hy : y=0
      · simp [hy,localTable]
      · rw [left_sum k y hy,ite_eq_right hy,mul_comm]
    _ = _ := by
      rw [zero_removed,mul_zero,AddChar.map_zero_eq_one]
      simp_rw [mul_comm n]
      rw [full_char]

theorem localK_symm (h n k : ZMod p) : localK h n k = localK n h k := by
  unfold localK freq
  rw [sum_comm]
  apply sum_congr rfl
  intro y _
  apply sum_congr rfl
  intro x _
  rw [table_symm k x y, mul_comm (ZMod.stdAddChar (h*x))]

theorem no_frequency (k : ZMod p) :
    localK 0 0 k = ((if k=0 then (p:ℂ) else 0)-1)*((p:ℂ)-1) := by
  simpa using one_frequency_zero 0 k

/-- The simultaneous rescaling of h,n needs both to be units. It does not
require the shift coefficient k itself to be a unit. -/
theorem both_unit (h n k : ZMod p) (hh : h ≠ 0) (hn : n ≠ 0) :
    localK h n k = localK 1 1 (h*n*k) := by
  unfold localK freq
  rw [← Equiv.sum_comp (Equiv.mulLeft₀ h⁻¹ (inv_ne_zero hh))
    (fun x => ∑ y, ZMod.stdAddChar (h*x) * ZMod.stdAddChar (n*y) * localTable k x y)]
  apply sum_congr rfl
  intro x _
  rw [← Equiv.sum_comp (Equiv.mulLeft₀ n⁻¹ (inv_ne_zero hn))
    (fun y => ZMod.stdAddChar (h*((Equiv.mulLeft₀ h⁻¹ (inv_ne_zero hh)) x)) *
      ZMod.stdAddChar (n*y) * localTable k ((Equiv.mulLeft₀ h⁻¹ (inv_ne_zero hh)) x) y)]
  apply sum_congr rfl
  intro y _
  change ZMod.stdAddChar (h*(h⁻¹*x)) * ZMod.stdAddChar (n*(n⁻¹*y)) *
      localTable k (h⁻¹*x) (n⁻¹*y) =
    ZMod.stdAddChar (1*x) * ZMod.stdAddChar (1*y) * localTable (h*n*k) x y
  have hhx : h*(h⁻¹*x)=x := by rw [← mul_assoc,mul_inv_cancel₀ hh,one_mul]
  have hny : n*(n⁻¹*y)=y := by rw [← mul_assoc,mul_inv_cancel₀ hn,one_mul]
  rw [hhx,hny,one_mul,one_mul]
  congr 1
  simp only [localTable, mul_eq_zero, inv_eq_zero, hh, hn, false_or]
  split
  · rfl
  · congr 1
    simp only [mul_inv_rev, inv_inv]
    ring

noncomputable def center (f : ZMod p → ZMod p → ℂ) (x y : ZMod p) : ℂ :=
  f x y - leftAvg f y - rightAvg f x + allAvg f

private theorem avg_swap (f : ZMod p → ZMod p → ℂ) :
    (∑ x, rightAvg f x) = ∑ y, leftAvg f y := by
  simp only [leftAvg,rightAvg,div_eq_mul_inv,← sum_mul]
  rw [sum_comm]

theorem center_left_zero (f : ZMod p → ZMod p → ℂ) (y : ZMod p) :
    (∑ x, center f x y)=0 := by
  simp only [center,sum_sub_distrib,sum_add_distrib,sum_const,Finset.card_univ,ZMod.card,nsmul_eq_mul]
  rw [avg_swap,leftAvg,allAvg]
  field_simp [pc0 (p := p)]
  ring

theorem center_right_zero (f : ZMod p → ZMod p → ℂ) (x : ZMod p) :
    (∑ y, center f x y)=0 := by
  simp only [center,sum_sub_distrib,sum_add_distrib,sum_const,Finset.card_univ,ZMod.card,nsmul_eq_mul]
  rw [rightAvg,allAvg]
  field_simp [pc0 (p := p)]
  ring

private theorem freq_sub (f g : ZMod p → ZMod p → ℂ) (h n : ZMod p) :
    freq (fun x y => f x y-g x y) h n=freq f h n-freq g h n := by
  simp only [freq,mul_sub,sum_sub_distrib]

private theorem freq_add (f g : ZMod p → ZMod p → ℂ) (h n : ZMod p) :
    freq (fun x y => f x y+g x y) h n=freq f h n+freq g h n := by
  simp only [freq,mul_add,sum_add_distrib]

private theorem freq_alone_left (f : ZMod p → ℂ) (h n : ZMod p) (hn : n ≠ 0) :
    freq (fun x _ => f x) h n=0 := by
  unfold freq
  apply sum_eq_zero
  intro x _
  simp only [mul_comm (_*_ ) (f x), ← mul_assoc, ← mul_sum]
  simp_rw [mul_comm n]
  rw [full_char,ite_eq_right hn,mul_zero]

private theorem freq_alone_right (f : ZMod p → ℂ) (h n : ZMod p) (hh : h ≠ 0) :
    freq (fun _ y => f y) h n=0 := by
  unfold freq
  rw [sum_comm]
  apply sum_eq_zero
  intro y _
  simp only [mul_assoc, ← sum_mul]
  simp_rw [mul_comm h]
  rw [full_char,ite_eq_right hh,zero_mul]

/-- Subtracting the two one-sided averages and adding the one shared
average is exactly the simultaneous nonzero Fourier projector.
This is finite inclusion-exclusion, not independent absolute bounds. -/
theorem center_mask (f : ZMod p → ZMod p → ℂ) (h n : ZMod p) :
    freq (center f) h n = if h=0 ∨ n=0 then 0 else freq f h n := by
  by_cases hh : h=0
  · subst h
    simp only [true_or,ite_true,freq,zero_mul,AddChar.map_zero_eq_one,one_mul]
    rw [sum_comm]
    simp only [← mul_sum,center_left_zero,mul_zero,sum_const_zero]
  by_cases hn : n=0
  · subst n
    simp only [or_true,ite_true,freq,zero_mul,AddChar.map_zero_eq_one,mul_one]
    simp only [← mul_sum,center_right_zero,mul_zero,sum_const_zero]
  rw [ite_eq_right (not_or.mpr ⟨hh,hn⟩)]
  unfold center
  rw [freq_add,freq_sub,freq_sub,
    freq_alone_right _ _ _ hh,freq_alone_left _ _ _ hn,
    freq_alone_right _ _ _ hh,sub_zero,sub_zero,add_zero]

/-- Simultaneous omission term in the primal table. The two single
terms preserve the unit constraint on their unprojected variable. -/
theorem centered_localTable (k x y : ZMod p) :
    center (localTable k) x y =
      localTable k x y - (if y=0 then 0 else defect k) -
        (if x=0 then 0 else defect k) +(1-(1:ℂ)/p)*defect k := by
  rw [center,left_projection,right_projection,double_projection]

theorem defect_of_mul_unit (a k : ZMod p) (ha : a ≠ 0) :
    defect (a*k) = defect k := by
  simp [defect,ha]


section CRT
variable {m n : ℕ} [NeZero m] [NeZero n] [NeZero (m*n)]

private theorem embed_right (z : ℤ) :
    ZMod.stdAddChar (((n:ℤ)*z : ℤ) : ZMod (m*n)) =
      ZMod.stdAddChar (z:ZMod m) := by
  rw [ZMod.stdAddChar_coe,ZMod.stdAddChar_coe]
  congr 1
  push_cast
  have hm : (m:ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne m)
  have hn : (n:ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne n)
  field_simp

private theorem embed_left (z : ℤ) :
    ZMod.stdAddChar (((m:ℤ)*z : ℤ) : ZMod (m*n)) =
      ZMod.stdAddChar (z:ZMod n) := by
  rw [ZMod.stdAddChar_coe,ZMod.stdAddChar_coe]
  congr 1
  push_cast
  have hm : (m:ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne m)
  have hn : (n:ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne n)
  field_simp

/-- Factor the actual standard phase over arbitrary coprime factors.
The inverse multipliers say exactly which CRT normalization is used. -/
theorem crt_phase (hmn : m.Coprime n) (x : ZMod (m*n)) :
    let z := ZMod.chineseRemainder hmn x
    ZMod.stdAddChar x =
      ZMod.stdAddChar ((n:ZMod m)⁻¹*z.1) * ZMod.stdAddChar ((m:ZMod n)⁻¹*z.2) := by
  let E := ZMod.chineseRemainder hmn
  let a := (n:ZMod m)⁻¹*(E x).1
  let b := (m:ZMod n)⁻¹*(E x).2
  have ha := ZMod.mul_inv_of_unit (n:ZMod m) ((ZMod.isUnit_iff_coprime n m).mpr hmn.symm)
  have hb := ZMod.mul_inv_of_unit (m:ZMod n) ((ZMod.isUnit_iff_coprime m n).mpr hmn)
  have he : (((n:ℤ)*a.val+(m:ℤ)*b.val : ℤ) : ZMod (m*n)) = x := by
    apply E.injective
    simp only [map_intCast]
    apply Prod.ext
    · change (((n:ℤ)*a.val+(m:ℤ)*b.val : ℤ):ZMod m)=(E x).1
      simp only [Int.cast_add,Int.cast_mul,Int.cast_natCast,ZMod.natCast_self,zero_mul,add_zero,
        ZMod.natCast_zmod_val]
      simp only [a,← mul_assoc,ha,one_mul]
    · change (((n:ℤ)*a.val+(m:ℤ)*b.val : ℤ):ZMod n)=(E x).2
      simp only [Int.cast_add,Int.cast_mul,Int.cast_natCast,ZMod.natCast_self,zero_mul,zero_add,
        ZMod.natCast_zmod_val]
      simp only [b,← mul_assoc,hb,one_mul]

  change ZMod.stdAddChar x = ZMod.stdAddChar a * ZMod.stdAddChar b
  conv_lhs => rw [← he]
  rw [Int.cast_add,AddChar.map_add_eq_mul,embed_right (m := m),embed_left (n := n)]
  simp only [Int.cast_natCast,ZMod.natCast_zmod_val]

private theorem map_unit_inv {m n : ℕ} (f : ZMod m →+* ZMod n)
    (z : ZMod m) (hz : IsUnit z) : f z⁻¹ = (f z)⁻¹ := by
  have hu := hz.map f
  apply hu.mul_left_cancel
  rw [← map_mul,ZMod.mul_inv_of_unit _ hz,map_one,ZMod.mul_inv_of_unit _ hu]

/-- Full two-variable phase and unit inverse split in the genuine Chinese
remainder chart. The inverse applies only on the original unit support. -/
theorem crt_unit_phase (hmn : m.Coprime n) (h k j x y : ZMod (m*n))
    (hu : IsUnit x) (hv : IsUnit y) :
    let E := ZMod.chineseRemainder hmn
    let (hm,hn) := E h
    let (km,kn) := E k
    let (jm,jn) := E j
    let (xm,xn) := E x
    let (ym,yn) := E y
    ZMod.stdAddChar (h*x+k*y+(x*y)⁻¹*j) =
      ZMod.stdAddChar ((n:ZMod m)⁻¹*(hm*xm+km*ym+(xm*ym)⁻¹*jm)) *
      ZMod.stdAddChar ((m:ZMod n)⁻¹*(hn*xn+kn*yn+(xn*yn)⁻¹*jn)) := by
  let E := ZMod.chineseRemainder hmn
  let L := (RingHom.fst (ZMod m) (ZMod n)).comp E.toRingHom
  let R := (RingHom.snd (ZMod m) (ZMod n)).comp E.toRingHom
  have hl : L (h*x+k*y+(x*y)⁻¹*j) =
      L h*L x+L k*L y+(L x*L y)⁻¹*L j := by
    simp only [map_add,map_mul,map_unit_inv L _ (hu.mul hv)]
  have hr : R (h*x+k*y+(x*y)⁻¹*j) =
      R h*R x+R k*R y+(R x*R y)⁻¹*R j := by
    simp only [map_add,map_mul,map_unit_inv R _ (hu.mul hv)]
  change ZMod.stdAddChar (h*x+k*y+(x*y)⁻¹*j) = 
      ZMod.stdAddChar ((n:ZMod m)⁻¹*(L h*L x+L k*L y+(L x*L y)⁻¹*L j)) *
      ZMod.stdAddChar ((m:ZMod n)⁻¹*(R h*R x+R k*R y+(R x*R y)⁻¹*R j))
  rw [← hl,← hr]
  exact crt_phase hmn _

end CRT


section Release
variable {D W : ℕ} [NeZero D] [NeZero W] [NeZero (D*W)]

/-- Coordinates for a complete quotient release with a CRT prime
projection. The ordinary frequency release takes D=1. -/
noncomputable def release (hc : D.Coprime W) (m : ℕ)
    (z : ZMod (D*W) × ℤ) : ZMod D × ℤ :=
  ((ZMod.chineseRemainder hc z.1).1,(m:ℤ)*z.1.val+W*z.2)

omit [NeZero D] [NeZero W] in
private theorem cast_release_rhs (hc : D.Coprime W) (m : ℕ)
    (l : ZMod (D*W)) (j : ℤ) :
    (((m:ℤ)*l.val+(W:ℤ)*j : ℤ) : ZMod W) =
      (m:ZMod W)*(ZMod.chineseRemainder hc l).2 := by
  have h := congrArg (fun a : ZMod (D*W) => (ZMod.chineseRemainder hc a).2)
    (ZMod.natCast_zmod_val l)
  simp only [map_natCast,Prod.snd_natCast] at h
  simp only [Int.cast_mul,Int.cast_add,Int.cast_natCast,ZMod.natCast_self,zero_mul,add_zero,h]

omit [NeZero D] in
/-- In the physical quotient release, every (local CRT representative,
new integer label) occurs exactly once. The normalization 1/m and any
averaging over the D factor are analytic inputs, not multiplicities
introduced by this bijection. -/
theorem release_bijective (hc : D.Coprime W) (m : ℕ) (hm : m.Coprime W) :
    Function.Bijective (release hc m) := by
  let E := ZMod.chineseRemainder hc
  have hmU : IsUnit (m:ZMod W) := (ZMod.isUnit_iff_coprime m W).mpr hm
  constructor
  · rintro ⟨l,i⟩ ⟨l',j⟩ he
    have h1 := congrArg Prod.fst he
    have h2 := congrArg Prod.snd he
    change ((m:ℤ)*l.val+W*i) = ((m:ℤ)*l'.val+W*j) at h2
    have h := congrArg (fun z : ℤ => (z:ZMod W)) h2
    rw [cast_release_rhs hc m l i,cast_release_rhs hc m l' j] at h
    have hl : l=l' := E.injective (Prod.ext h1 (hmU.mul_left_cancel h))
    subst l'
    have hij := mul_left_cancel₀ (Int.natCast_ne_zero.mpr (NeZero.ne W)) (add_left_cancel h2)
    exact Prod.ext rfl hij
  · rintro ⟨d,k⟩
    let l := E.symm (d,(m:ZMod W)⁻¹*k)
    have hE : E l=(d,(m:ZMod W)⁻¹*k) := E.apply_symm_apply _
    have hwr : (k:ZMod W) = (m:ZMod W)*l.val := by
      have hv := congrArg (fun a : ZMod (D*W) => (E a).2) (ZMod.natCast_zmod_val l)
      simp only [map_natCast,Prod.snd_natCast] at hv
      rw [hv,hE,← mul_assoc,ZMod.mul_inv_of_unit _ hmU,one_mul]
    have hv : (W:ℤ) ∣ k-(m:ℤ)*l.val := by
      apply (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp
      simp only [Int.cast_sub,Int.cast_mul,Int.cast_natCast,hwr,sub_self]
    obtain ⟨j,hj⟩ := hv
    refine ⟨(l,j), Prod.ext ?_ ?_⟩
    · change (E l).1 = d
      exact congrArg Prod.fst hE
    · change (m:ℤ)*l.val+W*j=k
      linear_combination -hj

omit [NeZero D] [NeZero W] [NeZero (D*W)] in
/-- The free integer label maps to the physical residue modulo W made
in the Poisson release. Only the additional averaging variable is free. -/
theorem release_residue (hc : D.Coprime W) (m : ℕ) {g : ℕ}
    (hm : m ∣ g) (d : ℤ) (l : ZMod (D*W)) (j : ℤ) :
    let k := (release hc m (l,j)).2
    ((d + (g/m:ℕ)*k : ℤ):ZMod W) = ((d+g*l.val : ℤ):ZMod W) := by
  change ((d+(g/m:ℕ)*((m:ℤ)*l.val+W*j) : ℤ):ZMod W) = ((d+g*l.val : ℤ):ZMod W)
  simp only [Int.cast_add,Int.cast_mul,Int.cast_natCast,ZMod.natCast_self,zero_mul,add_zero]
  rw [← mul_assoc,← Nat.cast_mul,Nat.div_mul_cancel hm]

end Release

#print axioms left_projection
#print axioms right_projection
#print axioms double_projection
#print axioms one_frequency_zero
#print axioms both_unit
#print axioms center_left_zero
#print axioms center_right_zero
#print axioms center_mask
#print axioms centered_localTable
#print axioms defect_of_mul_unit
#print axioms crt_phase
#print axioms crt_unit_phase
#print axioms release_bijective
#print axioms release_residue
end GoldbachCollab.DoubleCompletionProjection
