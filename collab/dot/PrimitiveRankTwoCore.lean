import DoubleCompletionProjection
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

open Finset
namespace GoldbachCollab.PrimitiveRankTwoCore

section RankChange
variable {R : Type*} [CommRing R] [Fintype Rˣ]

/-- Rank two and three defined using group inverses, including composite
moduli. Neither inverts a nonunit. -/
noncomputable def kl2 (e : AddChar R ℂ) (z : R) : ℂ :=
  ∑ v : Rˣ, e ((v:R) + z * ((v⁻¹ : Rˣ) : R))

noncomputable def kl3 (e : AddChar R ℂ) (z : R) : ℂ :=
  ∑ v : Rˣ, ∑ r : Rˣ, e ((v:R) + (r:R) + z * (((v*r)⁻¹ : Rˣ) : R))

/-- The exact rank drop uses the coordinate x = w/(v*r).  The rank-two
argument is w/x and the full k dependence is now an additive phase. -/
theorem rank_change (e : AddChar R ℂ) (w : Rˣ) (k : R) :
    kl3 e ((w:R)*k) =
      ∑ x : Rˣ, e (k*(x:R)) * kl2 e ((w/x:Rˣ):R) := by
  classical
  unfold kl3 kl2
  simp only [mul_sum]
  conv_rhs => rw [sum_comm]
  apply sum_congr rfl
  intro v _
  rw [← Equiv.sum_comp (Equiv.divLeft (w/v))
    (fun x : Rˣ => e (k*(x:R)) * e ((v:R) + ((w/x:Rˣ):R) * ((v⁻¹:Rˣ):R)))]
  apply sum_congr rfl
  intro r _
  change e ((v:R)+(r:R)+(w:R)*k*(((v*r)⁻¹:Rˣ):R)) =
    e (k*((w/v/r:Rˣ):R)) * e ((v:R)+((w/(w/v/r):Rˣ):R)*((v⁻¹:Rˣ):R))
  have h1 : w / v / r = w * (v*r)⁻¹ := by simp [div_eq_mul_inv, mul_comm, mul_assoc]
  have h2 : w / (w / v / r) * v⁻¹ = r := by
    simp only [div_eq_mul_inv, mul_inv_rev, inv_inv]
    calc
      _ = (w*w⁻¹)*(v*v⁻¹)*r := by ac_rfl
      _ = _ := by simp
  have h2' : ((w/(w/v/r):Rˣ):R)*((v⁻¹:Rˣ):R) = (r:R) :=
    congrArg (fun q : Rˣ => (q:R)) h2
  rw [h2',← AddChar.map_add_eq_mul,h1]
  congr 1
  change _ = k*((w:R)*(((v*r)⁻¹:Rˣ):R))+((v:R)+(r:R))
  ring

variable {A B : Type*} [Fintype A] [Fintype B]

/-- Finite bilinear version with completely arbitrary coefficients and
linear arguments. For k=a*t-b*s use f(a)=-a*t and g(b)=b*s. -/
theorem weighted_rank_change (e : AddChar R ℂ) (w : Rˣ)
    (alpha : A → ℂ) (beta : B → ℂ) (f : A → R) (g : B → R) :
    (∑ a, ∑ b, alpha a * beta b * kl3 e ((w:R)*(f a+g b))) =
      ∑ x : Rˣ,
        (∑ a, alpha a * e (f a*(x:R))) *
        (∑ b, beta b * e (g b*(x:R))) *
        kl2 e ((w/x:Rˣ):R) := by
  classical
  simp_rw [rank_change]
  simp only [mul_sum,sum_mul]
  conv_lhs =>
    enter [2, a]
    rw [sum_comm]
  conv_lhs => rw [sum_comm]
  apply sum_congr rfl
  intro x _
  conv_lhs => rw [sum_comm]
  apply sum_congr rfl
  intro b _
  apply sum_congr rfl
  intro a _
  rw [add_mul,AddChar.map_add_eq_mul]
  ring

end RankChange

section PrimeMean
variable {p : ℕ} [Fact p.Prime]
private noncomputable abbrev ep := (ZMod.stdAddChar (N := p))

private noncomputable def unitNz : (ZMod p)ˣ ≃ {x : ZMod p // x ≠ 0} where
  toFun x := ⟨x, x.ne_zero⟩
  invFun x := Units.mk0 x.1 x.2
  left_inv _x := Units.ext rfl
  right_inv _x := Subtype.ext rfl

theorem prime_unit_sum : (∑ u : (ZMod p)ˣ, ep (u:ZMod p)) = -1 := by
  classical
  have hs : (∑ x : ZMod p, ep x) = 0 := by
    simpa using AddChar.sum_mulShift (1 : ZMod p) (ZMod.isPrimitive_stdAddChar p)
  have h := sum_erase_add (s := (univ : Finset (ZMod p))) (f := ep) (mem_univ 0)
  rw [hs, AddChar.map_zero_eq_one] at h
  have hh : (∑ x ∈ (univ : Finset (ZMod p)).erase 0, ep x) = -1 := by
    linear_combination h
  rw [← hh]
  rw [sum_subtype (p := fun x : ZMod p => x ≠ 0) _ (by simp) (fun x => ep x)]
  exact (Equiv.sum_comp (unitNz (p := p)) (fun x => ep x.1))

/-- The unnormalized rank-two principal multiplier is exactly 1.
This survives a fixed unit scaling of its argument. -/
theorem kl2_prime_unit_sum (z : (ZMod p)ˣ) :
    (∑ u : (ZMod p)ˣ, kl2 ep ((u*z:(ZMod p)ˣ):ZMod p)) = 1 := by
  classical
  unfold kl2
  rw [sum_comm]
  simp only [AddChar.map_add_eq_mul, ← mul_sum]
  have h (v : (ZMod p)ˣ) :
      (∑ u : (ZMod p)ˣ, ep (↑(u * z) * ↑v⁻¹ : ZMod p)) = -1 := by
    change (∑ u : (ZMod p)ˣ, ep ((u:ZMod p) * (z:ZMod p) * (↑v⁻¹:ZMod p))) = -1
    rw [← prime_unit_sum (p := p)]
    have he := Equiv.sum_comp (Equiv.mulRight (z*v⁻¹)) (fun u => ep (u:ZMod p))
    change (∑ u : (ZMod p)ˣ, ep ((u*(z*v⁻¹):(ZMod p)ˣ):ZMod p)) = _ at he
    simpa only [Units.val_mul, mul_assoc] using he
  simp_rw [h, ← sum_mul, prime_unit_sum]
  ring

noncomputable def kl2PrimePrimitive (z : ZMod p) : ℂ :=
  kl2 ep z - ((p-1:ℕ):ℂ)⁻¹

end PrimeMean

section PrimitiveProjector
variable {I X Y Z : Type*} [Fintype X] [Fintype Y] [Fintype Z]

/-- Remove the principal component along one coordinate; averages are over
the entire finite coordinate type (a unit group in the application). -/
noncomputable def centerAlong {J : Type*} [Fintype J] (plug : I → J → I) :
    (I → ℂ) →ₗ[ℂ] (I → ℂ) :=
  LinearMap.pi fun i =>
    LinearMap.proj i - (Fintype.card J : ℂ)⁻¹ • ∑ j : J, LinearMap.proj (plug i j)

@[simp] theorem centerAlong_apply {J : Type*} [Fintype J] (plug : I → J → I)
    (f : I → ℂ) (i : I) :
    centerAlong plug f i = f i - (Fintype.card J : ℂ)⁻¹ * ∑ j, f (plug i j) := by
  simp [centerAlong, smul_eq_mul]

/-- Remove the local principal component at all three primes, without
choosing characters. In the CRT chart this is Pi_prim. -/
noncomputable def prim3 : ((X × Y × Z) → ℂ) →ₗ[ℂ] ((X × Y × Z) → ℂ) :=
  (centerAlong (fun i x : _ => (x,i.2))).comp <|
  (centerAlong (fun i y : _ => (i.1,y,i.2.2))).comp <|
   centerAlong (fun i z : _ => (i.1,i.2.1,z))

noncomputable def centered {J : Type*} [Fintype J] (f : J → ℂ) (j : J) : ℂ :=
  f j - (Fintype.card J : ℂ)⁻¹ * ∑ u : J, f u

/-- The correction is one principal constant in each CRT factor, not one
global additive scalar. -/
theorem prim3_separated (f : X → ℂ) (g : Y → ℂ) (h : Z → ℂ) (i : X × Y × Z) :
    prim3 (fun j => f j.1 * g j.2.1 * h j.2.2) i =
      centered f i.1 * centered g i.2.1 * centered h i.2.2 := by
  simp only [prim3, LinearMap.comp_apply]
  have hz (j : X × Y × Z) :
      centerAlong (fun i z => (i.1,i.2.1,z))
          (fun j => f j.1 * g j.2.1 * h j.2.2) j =
        f j.1 * g j.2.1 * centered h j.2.2 := by
    simp only [centerAlong_apply,centered,← mul_sum]
    ring
  rw [show centerAlong (fun i z => (i.1,i.2.1,z))
      (fun j => f j.1 * g j.2.1 * h j.2.2) =
      (fun j => f j.1 * g j.2.1 * centered h j.2.2) from funext hz]
  have hy (j : X × Y × Z) :
      centerAlong (fun i y => (i.1,y,i.2.2))
          (fun j => f j.1 * g j.2.1 * centered h j.2.2) j =
        f j.1 * centered g j.2.1 * centered h j.2.2 := by
    simp only [centerAlong_apply,centered,← sum_mul,← mul_sum]
    ring
  rw [show centerAlong (fun i y => (i.1,y,i.2.2))
      (fun j => f j.1 * g j.2.1 * centered h j.2.2) =
      (fun j => f j.1 * centered g j.2.1 * centered h j.2.2) from funext hy]
  simp only [centerAlong_apply,centered,← sum_mul]
  ring

theorem centered_const {J : Type*} [Fintype J] [Nonempty J] (c : ℂ) (j : J) :
    centered (fun _ : J => c) j = 0 := by
  simp [centered, nsmul_eq_mul, Nat.cast_ne_zero.mpr Fintype.card_ne_zero]

/-- For a product term, changing a CRT argument to zero makes that local
factor constant in the multiplier. Any of the three local constants is
then killed, irrespective of the other two factors. -/
theorem prim3_kills_local_constant [Nonempty X] [Nonempty Y] [Nonempty Z]
    (f : X → ℂ) (g : Y → ℂ) (h : Z → ℂ) (i : X × Y × Z)
    (bad : (∃ c, f = fun _ => c) ∨ (∃ c, g = fun _ => c) ∨ (∃ c, h = fun _ => c)) :
    prim3 (fun j => f j.1 * g j.2.1 * h j.2.2) i = 0 := by
  rw [prim3_separated]
  rcases bad with (⟨c,rfl⟩|⟨c,rfl⟩|⟨c,rfl⟩) <;> simp [centered_const]

end PrimitiveProjector

section CRT

open GoldbachCollab.DoubleCompletionProjection
variable {m n : ℕ} [NeZero m] [NeZero n] [NeZero (m*n)]

noncomputable def crtUnits (hc : m.Coprime n) :
    (ZMod (m*n))ˣ ≃* (ZMod m)ˣ × (ZMod n)ˣ :=
  (Units.mapEquiv (ZMod.chineseRemainder hc).toMulEquiv).trans MulEquiv.prodUnits

omit [NeZero m] [NeZero n] [NeZero (m*n)] in
private theorem crtUnits_coe (hc : m.Coprime n) (x : (ZMod (m*n))ˣ) :
    ZMod.chineseRemainder hc (x:ZMod (m*n)) =
      (((crtUnits hc x).1 : ZMod m), ((crtUnits hc x).2 : ZMod n)) := rfl

private noncomputable abbrev scaleChar {R : Type*} [CommRing R]
    (e : AddChar R ℂ) (a : R) : AddChar R ℂ := e.compAddMonoidHom (AddMonoidHom.mulLeft a)

private theorem unit_inv_mul {R : Type*} [CommRing R] (u : Rˣ) :
    (u:R)*((u⁻¹:Rˣ):R) = 1 :=
  congrArg (fun z : Rˣ => (z:R)) (mul_inv_cancel u)

/-- Scaling a phase by a unit scales the rank-two argument by its square. -/
theorem kl2_scaleUnit {R : Type*} [CommRing R] [Fintype Rˣ]
    (e : AddChar R ℂ) (a : Rˣ) (z : R) :
    kl2 (scaleChar e (a:R)) z = kl2 e ((a:R)^2*z) := by
  unfold kl2
  rw [← Equiv.sum_comp (Equiv.mulLeft a)
    (fun v : Rˣ => e ((v:R)+(a:R)^2*z*((v⁻¹:Rˣ):R)))]
  apply sum_congr rfl
  intro v _
  change e ((a:R)*((v:R)+z*((v⁻¹:Rˣ):R))) =
    e (((a*v:Rˣ):R)+(a:R)^2*z*(((a*v)⁻¹:Rˣ):R))
  congr 1
  simp only [Units.val_mul, mul_inv_rev]
  have ho : (a:R)^2*z*(((v⁻¹:Rˣ):R)*((a⁻¹:Rˣ):R)) =
      ((a:R)*((a⁻¹:Rˣ):R))*((a:R)*z*((v⁻¹:Rˣ):R)) := by ring
  rw [ho, unit_inv_mul, one_mul]
  ring

/-- Analogous cubic scaling at rank three, still for arbitrary arguments. -/
theorem kl3_scaleUnit {R : Type*} [CommRing R] [Fintype Rˣ]
    (e : AddChar R ℂ) (a : Rˣ) (z : R) :
    kl3 (scaleChar e (a:R)) z = kl3 e ((a:R)^3*z) := by
  unfold kl3
  conv_rhs =>
    rw [← Equiv.sum_comp (Equiv.mulLeft a)
      (fun v : Rˣ => ∑ r : Rˣ, e ((v:R)+(r:R)+(a:R)^3*z*(((v*r)⁻¹:Rˣ):R)))]
  apply sum_congr rfl
  intro v _
  change _ = ∑ r : Rˣ, e (((a*v:Rˣ):R)+(r:R)+(a:R)^3*z*(((a*v*r)⁻¹:Rˣ):R))
  rw [← Equiv.sum_comp (Equiv.mulLeft a)
    (fun r : Rˣ => e (((a*v:Rˣ):R)+(r:R)+(a:R)^3*z*(((a*v*r)⁻¹:Rˣ):R)))]
  apply sum_congr rfl
  intro r _
  change e ((a:R)*((v:R)+(r:R)+z*(((v*r)⁻¹:Rˣ):R))) =
    e (((a*v:Rˣ):R)+((a*r:Rˣ):R)+(a:R)^3*z*(((a*v*(a*r))⁻¹:Rˣ):R))
  congr 1
  simp only [Units.val_mul, mul_inv_rev]
  have ho : (a:R)^3*z*(((r⁻¹:Rˣ):R)*((a⁻¹:Rˣ):R)*(((v⁻¹:Rˣ):R)*((a⁻¹:Rˣ):R))) =
      ((a:R)*((a⁻¹:Rˣ):R))^2*((a:R)*z*(((r⁻¹:Rˣ):R)*((v⁻¹:Rˣ):R))) := by ring
  rw [ho, unit_inv_mul, one_pow, one_mul]
  ring

private theorem phase_split (hc : m.Coprime n) (x : ZMod (m*n)) :
    ZMod.stdAddChar x =
      scaleChar ZMod.stdAddChar ((n:ZMod m)⁻¹) (ZMod.chineseRemainder hc x).1 *
      scaleChar ZMod.stdAddChar ((m:ZMod n)⁻¹) (ZMod.chineseRemainder hc x).2 :=
  crt_phase hc x

/-- CRT splitting of complete rank-two sums into the actual two scaled
additive phases. Either coprime factor is allowed to be composite. -/
theorem kl2_crt_char (hc : m.Coprime n) (z : ZMod (m*n)) :
    let z' := ZMod.chineseRemainder hc z
    kl2 ZMod.stdAddChar z =
      kl2 (scaleChar ZMod.stdAddChar ((n:ZMod m)⁻¹)) z'.1 *
      kl2 (scaleChar ZMod.stdAddChar ((m:ZMod n)⁻¹)) z'.2 := by
  dsimp only
  let E := ZMod.chineseRemainder hc
  let U := crtUnits hc
  have ht (u : (ZMod (m*n))ˣ) :
      E ((u:ZMod (m*n)) + z * ((u⁻¹: (ZMod (m*n))ˣ):ZMod (m*n))) =
        (((U u).1:ZMod m) + (E z).1*(((U u).1⁻¹ : (ZMod m)ˣ):ZMod m),
         ((U u).2:ZMod n) + (E z).2*(((U u).2⁻¹ : (ZMod n)ˣ):ZMod n)) := by
    change (ZMod.chineseRemainder hc) _ = _
    rw [map_add,map_mul,crtUnits_coe,crtUnits_coe,map_inv]
    rfl
  unfold kl2
  conv_lhs =>
    enter [2, u]
    rw [phase_split hc, ht u]
  rw [← Equiv.sum_comp U.toEquiv.symm
    (fun q : (ZMod (m*n))ˣ =>
      scaleChar ZMod.stdAddChar ((n:ZMod m)⁻¹)
        (((U q).1:ZMod m) + (E z).1*(((U q).1⁻¹ : (ZMod m)ˣ):ZMod m)) *
      scaleChar ZMod.stdAddChar ((m:ZMod n)⁻¹)
        (((U q).2:ZMod n) + (E z).2*(((U q).2⁻¹ : (ZMod n)ˣ):ZMod n)))]
  rw [Fintype.sum_prod_type]
  have hU (q : (ZMod m)ˣ × (ZMod n)ˣ) : U (U.toEquiv.symm q) = q :=
    U.toEquiv.apply_symm_apply q
  simp only [hU, ← mul_sum, ← sum_mul]
  rfl

/-- The same normalized CRT factorization at rank three, including
nonunit parameters for the zero-insertion argument. -/
theorem kl3_crt_char (hc : m.Coprime n) (z : ZMod (m*n)) :
    let z' := ZMod.chineseRemainder hc z
    kl3 ZMod.stdAddChar z =
      kl3 (scaleChar ZMod.stdAddChar ((n:ZMod m)⁻¹)) z'.1 *
      kl3 (scaleChar ZMod.stdAddChar ((m:ZMod n)⁻¹)) z'.2 := by
  dsimp only
  let E := ZMod.chineseRemainder hc
  let U := crtUnits hc
  let leftPhase := fun (u v : (ZMod m)ˣ) =>
    scaleChar ZMod.stdAddChar ((n:ZMod m)⁻¹) ((u:ZMod m) + (v:ZMod m) + (E z).1 * (((u*v)⁻¹ : (ZMod m)ˣ):ZMod m))
  let rightPhase := fun (u v : (ZMod n)ˣ) =>
    scaleChar ZMod.stdAddChar ((m:ZMod n)⁻¹) ((u:ZMod n) + (v:ZMod n) + (E z).2 * (((u*v)⁻¹ : (ZMod n)ˣ):ZMod n))
  have ht (u v : (ZMod (m*n))ˣ) :
      ZMod.stdAddChar ((u:ZMod (m*n)) + (v:ZMod (m*n)) + z * ((((u*v)⁻¹:(ZMod (m*n))ˣ)):ZMod (m*n))) =
        leftPhase (U u).1 (U v).1 * rightPhase (U u).2 (U v).2 := by
    rw [phase_split hc]
    dsimp only [leftPhase,rightPhase,E,U]
    simp only [map_add,map_mul,crtUnits_coe,map_inv]
    rfl
  change (∑ u : (ZMod (m*n))ˣ, ∑ v : (ZMod (m*n))ˣ, _) =
    (∑ u, ∑ v, leftPhase u v) * (∑ u, ∑ v, rightPhase u v)
  simp_rw [ht]
  rw [← Equiv.sum_comp U.toEquiv.symm
    (fun u => ∑ v, leftPhase (U u).1 (U v).1 * rightPhase (U u).2 (U v).2)]
  simp_rw [← Equiv.sum_comp U.toEquiv.symm
    (fun v => leftPhase _ (U v).1 * rightPhase _ (U v).2)]
  rw [Fintype.sum_prod_type]
  simp_rw [Fintype.sum_prod_type]
  have hU (q : (ZMod m)ˣ × (ZMod n)ˣ) : U (U.toEquiv.symm q) = q :=
    U.toEquiv.apply_symm_apply q
  simp only [hU, ← mul_sum, ← sum_mul]

omit [NeZero m] [NeZero n] [NeZero (m*n)] in
private theorem unitOfCoprime_inv_coe (hc : m.Coprime n) :
    (((ZMod.unitOfCoprime m hc)⁻¹ : (ZMod n)ˣ):ZMod n) = (m:ZMod n)⁻¹ := by
  have hu := (ZMod.isUnit_iff_coprime m n).2 hc
  apply hu.mul_left_cancel
  rw [ZMod.mul_inv_of_unit _ hu]
  exact unit_inv_mul (ZMod.unitOfCoprime m hc)

/-- Usual CRT normalization: square the inverse complementary modulus in
each rank-two argument. -/
theorem kl2_crt (hc : m.Coprime n) (z : ZMod (m*n)) :
    let z' := ZMod.chineseRemainder hc z
    kl2 ZMod.stdAddChar z =
      kl2 ZMod.stdAddChar (((n:ZMod m)⁻¹)^2*z'.1) *
      kl2 ZMod.stdAddChar (((m:ZMod n)⁻¹)^2*z'.2) := by
  dsimp only
  rw [kl2_crt_char hc z, ← unitOfCoprime_inv_coe hc, ← unitOfCoprime_inv_coe hc.symm]
  rw [kl2_scaleUnit,kl2_scaleUnit]

/-- At rank three the CRT multipliers are the corresponding cubes. -/
theorem kl3_crt (hc : m.Coprime n) (z : ZMod (m*n)) :
    let z' := ZMod.chineseRemainder hc z
    kl3 ZMod.stdAddChar z =
      kl3 ZMod.stdAddChar (((n:ZMod m)⁻¹)^3*z'.1) *
      kl3 ZMod.stdAddChar (((m:ZMod n)⁻¹)^3*z'.2) := by
  dsimp only
  rw [kl3_crt_char hc z, ← unitOfCoprime_inv_coe hc, ← unitOfCoprime_inv_coe hc.symm]
  rw [kl3_scaleUnit,kl3_scaleUnit]

end CRT

section ProjectedRankChange
variable {R A B X Y Z : Type*} [CommRing R] [Fintype Rˣ]
    [Fintype A] [Fintype B] [Fintype X] [Fintype Y] [Fintype Z]

/-- The arbitrary signed coefficient table is preserved exactly by the
primitive rank drop. All normalization and Poisson inputs are external. -/
theorem projected_weighted_rank_change (e : AddChar R ℂ) (w : X×Y×Z → Rˣ)
    (alpha : A → ℂ) (beta : B → ℂ) (f : A → R) (g : B → R) (i : X×Y×Z) :
    prim3 (fun j => ∑ a, ∑ b, alpha a * beta b * kl3 e ((w j:R)*(f a+g b))) i =
      ∑ x : Rˣ,
        ((∑ a, alpha a * e (f a*(x:R))) * (∑ b, beta b * e (g b*(x:R)))) *
        prim3 (fun j => kl2 e ((w j/x:Rˣ):R)) i := by
  let C := fun x : Rˣ => (∑ a, alpha a*e (f a*(x:R)))*(∑ b, beta b*e (g b*(x:R)))
  have h :
      (fun j : X×Y×Z => ∑ a, ∑ b, alpha a * beta b * kl3 e ((w j:R)*(f a+g b))) =
        ∑ x : Rˣ, C x • (fun j : X×Y×Z => kl2 e ((w j/x:Rˣ):R)) := by
    funext j
    calc
      _ = ∑ x : Rˣ, C x * kl2 e ((w j/x:Rˣ):R) :=
        weighted_rank_change e (w j) alpha beta f g
      _ = _ := (Finset.sum_apply j univ
        (fun x : Rˣ => C x • (fun j : X×Y×Z => kl2 e ((w j/x:Rˣ):R)))).symm
  rw [h,map_sum]
  simp [C,smul_eq_mul]

/-- Safe zero insertion, always after projection and with the original
linear coefficient weights included. This statement also covers an
arbitrary mask killing further atoms, not only a=0 or b=0. -/
theorem prim3_restore_omitted (c : A → B → ℂ) (atom : A → B → X×Y×Z → ℂ)
    (keep : A → B → Prop) [DecidableRel keep] (i : X×Y×Z)
    (hzero : ∀ a b, ¬keep a b → prim3 (atom a b) i = 0) :
    prim3 (fun j => ∑ a, ∑ b, if keep a b then c a b * atom a b j else 0) i =
      prim3 (fun j => ∑ a, ∑ b, c a b * atom a b j) i := by
  let F := fun a b => if keep a b then c a b • atom a b else (0 : X×Y×Z → ℂ)
  let G := fun a b => c a b • atom a b
  have hF : (fun j => ∑ a, ∑ b, if keep a b then c a b * atom a b j else 0) =
      ∑ a, ∑ b, F a b := by
    funext j
    calc
      _ = ∑ a, ∑ b, F a b j := by
        apply sum_congr rfl
        intro a _
        apply sum_congr rfl
        intro b _
        by_cases hb : keep a b <;> simp [F,hb,smul_eq_mul]
      _ = ∑ a, (∑ b, F a b) j :=
        sum_congr rfl fun a _ => (Finset.sum_apply j univ (F a)).symm
      _ = _ := (Finset.sum_apply j univ (fun a => ∑ b, F a b)).symm
  have hG : (fun j => ∑ a, ∑ b, c a b * atom a b j) = ∑ a, ∑ b, G a b := by
    ext j
    simp [G,smul_eq_mul]
  rw [hF,hG]
  change (LinearMap.proj (R := ℂ) i) _ = (LinearMap.proj (R := ℂ) i) _
  simp only [map_sum,LinearMap.proj_apply]
  apply sum_congr rfl
  intro a _
  apply sum_congr rfl
  intro b _
  by_cases hb : keep a b
  · simp only [F,G,ite_eq_left hb]
  · simp only [F,G,ite_eq_right hb,map_zero,map_smul,Pi.zero_apply]
    change 0 = c a b * prim3 (atom a b) i
    rw [hzero a b hb, mul_zero]

end ProjectedRankChange


section ThreePrimes
variable {d s t : ℕ} [Fact d.Prime] [Fact s.Prime] [Fact t.Prime]
    [NeZero (s*t)] [NeZero (d*(s*t))]

abbrev U3 (d s t : ℕ) := (ZMod d)ˣ × (ZMod s)ˣ × (ZMod t)ˣ

variable (hd : d.Coprime (s*t)) (ht : s.Coprime t)

noncomputable def crt3R : ZMod (d*(s*t)) ≃+* ZMod d × ZMod s × ZMod t :=
  (ZMod.chineseRemainder hd).trans
    (RingEquiv.prodCongr (RingEquiv.refl _) (ZMod.chineseRemainder ht))

noncomputable def crt3U : (ZMod (d*(s*t)))ˣ ≃* U3 d s t :=
  (crtUnits hd).trans (MulEquiv.prodCongr (MulEquiv.refl _) (crtUnits ht))

omit [NeZero (s*t)] [NeZero (d*(s*t))] in
private theorem crt3_coe (i : U3 d s t) :
    crt3R hd ht (((crt3U hd ht).symm i : (ZMod (d*(s*t)))ˣ):ZMod (d*(s*t))) =
      ((i.1:ZMod d),(i.2.1:ZMod s),(i.2.2:ZMod t)) := by
  have e (u : (ZMod (d*(s*t)))ˣ) :
      crt3R hd ht (u:ZMod (d*(s*t))) =
        (((crt3U hd ht u).1:ZMod d),((crt3U hd ht u).2.1:ZMod s),((crt3U hd ht u).2.2:ZMod t)) := rfl
  rw [e]
  have h : crt3U hd ht ((crt3U hd ht).symm i) = i := (crt3U hd ht).apply_symm_apply i
  rw [h]

/-- Actual complementary CRT factor, with exponent two or three for the
respective rank. The two right factors have an extra contribution from d. -/
noncomputable def crt3Scale (j : ℕ) : ZMod d × ZMod s × ZMod t :=
  ((((s*t:ℕ):ZMod d)⁻¹)^j,
   ((t:ZMod s)⁻¹)^j * (ZMod.chineseRemainder ht (((d:ZMod (s*t))⁻¹)^j)).1,
   ((s:ZMod t)⁻¹)^j * (ZMod.chineseRemainder ht (((d:ZMod (s*t))⁻¹)^j)).2)

theorem kl2_crt3 (z : ZMod (d*(s*t))) :
    let q := crt3R hd ht z
    let c := crt3Scale (d:=d) ht 2
    kl2 ZMod.stdAddChar z =
      kl2 ZMod.stdAddChar (c.1*q.1) *
        (kl2 ZMod.stdAddChar (c.2.1*q.2.1) * kl2 ZMod.stdAddChar (c.2.2*q.2.2)) := by
  dsimp only
  rw [kl2_crt hd z, kl2_crt ht]
  dsimp [crt3R,crt3Scale]
  simp only [map_mul,Prod.fst_mul,Prod.snd_mul,mul_assoc]

theorem kl3_crt3 (z : ZMod (d*(s*t))) :
    let q := crt3R hd ht z
    let c := crt3Scale (d:=d) ht 3
    kl3 ZMod.stdAddChar z =
      kl3 ZMod.stdAddChar (c.1*q.1) *
        (kl3 ZMod.stdAddChar (c.2.1*q.2.1) * kl3 ZMod.stdAddChar (c.2.2*q.2.2)) := by
  dsimp only
  rw [kl3_crt hd z, kl3_crt ht]
  dsimp [crt3R,crt3Scale]
  simp only [map_mul,Prod.fst_mul,Prod.snd_mul,mul_assoc]

/-- A zero in any CRT parameter produces a constant local rank-three
factor, thereby removing that atom in the triple primitive projector. -/
theorem prim3_kl3_nonunit_atom (z : ZMod (d*(s*t))) (i : U3 d s t)
    (bad : (crt3R hd ht z).1 = 0 ∨ (crt3R hd ht z).2.1 = 0 ∨ (crt3R hd ht z).2.2 = 0) :
    prim3 (fun j : U3 d s t => kl3 ZMod.stdAddChar
      ((((crt3U hd ht).symm j : (ZMod (d*(s*t)))ˣ):ZMod (d*(s*t)))*z)) i = 0 := by
  let q := crt3R hd ht z
  let c := crt3Scale (d:=d) ht 3
  let F : (ZMod d)ˣ → ℂ := fun u => kl3 ZMod.stdAddChar (c.1*((u:ZMod d)*q.1))
  let G : (ZMod s)ˣ → ℂ := fun u => kl3 ZMod.stdAddChar (c.2.1*((u:ZMod s)*q.2.1))
  let H : (ZMod t)ˣ → ℂ := fun u => kl3 ZMod.stdAddChar (c.2.2*((u:ZMod t)*q.2.2))
  have hf :
      (fun j : U3 d s t => kl3 ZMod.stdAddChar
        ((((crt3U hd ht).symm j : (ZMod (d*(s*t)))ˣ):ZMod (d*(s*t)))*z)) =
          fun j => F j.1 * G j.2.1 * H j.2.2 := by
    funext j
    rw [kl3_crt3 hd ht]
    simp only [map_mul,crt3_coe,Prod.fst_mul,Prod.snd_mul]
    change F j.1 * (G j.2.1 * H j.2.2) = _
    rw [mul_assoc]
  rw [hf]
  apply prim3_kills_local_constant
  change q.1 = 0 ∨ q.2.1 = 0 ∨ q.2.2 = 0 at bad
  rcases bad with hb|hb|hb
  · exact Or.inl ⟨kl3 ZMod.stdAddChar (0:ZMod d), funext fun u => by simp [F,hb]⟩
  · exact Or.inr (Or.inl ⟨kl3 ZMod.stdAddChar (0:ZMod s), funext fun u => by simp [G,hb]⟩)
  · exact Or.inr (Or.inr ⟨kl3 ZMod.stdAddChar (0:ZMod t), funext fun u => by simp [H,hb]⟩)


variable {A B : Type*} [Fintype A] [Fintype B]

/-- The literal finite first-box interface: the two signed modes may be
extended through zero after the CRT primitive projection, and the output
uses a single sum over x with an independent Fourier table for each mode.
The output K2 factor stays inside that same primitive projector. -/
theorem first_box_primitive_rank_drop (alpha : A → ℂ) (beta : B → ℂ)
    (a : A → ZMod (d*(s*t))) (b : B → ZMod (d*(s*t))) (i : U3 d s t) :
    let w := (crt3U hd ht).symm
    prim3 (fun j => ∑ aa, ∑ bb, if a aa ≠ 0 ∧ b bb ≠ 0 then
      alpha aa * beta bb * kl3 ZMod.stdAddChar
        ((w j:ZMod (d*(s*t)))* (-(a aa)*(t:ZMod (d*(s*t))) + b bb*(s:ZMod (d*(s*t)))))
      else 0) i =
        ∑ x : (ZMod (d*(s*t)))ˣ,
          ((∑ aa, alpha aa * ZMod.stdAddChar (-(a aa)*(t:ZMod (d*(s*t)))*(x:ZMod (d*(s*t))))) *
           (∑ bb, beta bb * ZMod.stdAddChar (b bb*(s:ZMod (d*(s*t)))*(x:ZMod (d*(s*t)))))) *
          prim3 (fun j => kl2 ZMod.stdAddChar ((w j/x:(ZMod (d*(s*t)))ˣ):ZMod (d*(s*t)))) i := by
  dsimp only
  let w := (crt3U hd ht).symm
  let f := fun aa => -(a aa)*(t:ZMod (d*(s*t)))
  let g := fun bb => b bb*(s:ZMod (d*(s*t)))
  let atom := fun aa bb (j : U3 d s t) =>
    kl3 ZMod.stdAddChar ((w j:ZMod (d*(s*t)))*(f aa+g bb))
  have hz (aa : A) (bb : B) (h : ¬ (a aa ≠ 0 ∧ b bb ≠ 0)) : prim3 (atom aa bb) i = 0 := by
    apply prim3_kl3_nonunit_atom hd ht
    classical
    by_cases ha : a aa = 0
    · apply Or.inr ∘ Or.inl
      change (crt3R hd ht (-(a aa)*(t:ZMod (d*(s*t))) + b bb*(s:ZMod (d*(s*t))))).2.1 = 0
      simp only [ha,neg_zero,zero_mul,zero_add,map_mul,map_natCast,Prod.snd_mul,Prod.fst_mul,
        Prod.snd_natCast,Prod.fst_natCast,ZMod.natCast_self,mul_zero]
    · have hb : b bb = 0 := by by_contra hb; exact h ⟨ha,hb⟩
      apply Or.inr ∘ Or.inr
      change (crt3R hd ht (-(a aa)*(t:ZMod (d*(s*t))) + b bb*(s:ZMod (d*(s*t))))).2.2 = 0
      simp only [hb,zero_mul,add_zero,map_mul,map_natCast,Prod.snd_mul,
        Prod.snd_natCast,ZMod.natCast_self,mul_zero]
  calc
    _ = prim3 (fun j => ∑ aa, ∑ bb, alpha aa * beta bb * atom aa bb j) i :=
      prim3_restore_omitted (fun aa bb => alpha aa * beta bb) atom
        (fun aa bb => a aa ≠ 0 ∧ b bb ≠ 0) i hz
    _ = _ := projected_weighted_rank_change ZMod.stdAddChar w alpha beta f g i


omit [NeZero (s*t)] [NeZero (d*(s*t))] in
private theorem crt3Scale_units (hd : d.Coprime (s*t)) (j : ℕ) : IsUnit (crt3Scale (d:=d) ht j).1 ∧
    IsUnit (crt3Scale (d:=d) ht j).2.1 ∧ IsUnit (crt3Scale (d:=d) ht j).2.2 := by
  have hD : IsUnit (((d:ZMod (s*t))⁻¹)^j) := by
    rw [← unitOfCoprime_inv_coe hd]
    exact (Units.isUnit _).pow j
  have h1 : IsUnit (((((s*t:ℕ):ZMod d)⁻¹)^j)) := by
    rw [← unitOfCoprime_inv_coe hd.symm]
    exact (Units.isUnit _).pow j
  have h2 : IsUnit (((t:ZMod s)⁻¹)^j) := by
    rw [← unitOfCoprime_inv_coe ht.symm]
    exact (Units.isUnit _).pow j
  have h3 : IsUnit (((s:ZMod t)⁻¹)^j) := by
    rw [← unitOfCoprime_inv_coe ht]
    exact (Units.isUnit _).pow j
  exact ⟨h1, h2.mul (hD.map ((RingHom.fst _ _).comp (ZMod.chineseRemainder ht).toRingHom)),
    h3.mul (hD.map ((RingHom.snd _ _).comp (ZMod.chineseRemainder ht).toRingHom))⟩

private theorem centered_prime_kl2 {p : ℕ} [Fact p.Prime] (v : ZMod p) (hv : IsUnit v)
    (u : (ZMod p)ˣ) :
    centered (fun x : (ZMod p)ˣ => kl2 ep ((x:ZMod p)*v)) u =
      kl2PrimePrimitive ((u:ZMod p)*v) := by
  obtain ⟨a,rfl⟩ := hv
  rw [centered, kl2PrimePrimitive,ZMod.card_units]
  simp only [← Units.val_mul,kl2_prime_unit_sum,mul_one]

/-- For unit arguments the projected rank-two sum is literally the product
of the three locally centered Kl2 factors. The scaling is the actual CRT
scaling and the argument remains w/x in the main rank-drop theorem. -/
theorem prim3_kl2_unit_product (v : (ZMod (d*(s*t)))ˣ) (i : U3 d s t) :
    let q := crt3R hd ht (v:ZMod (d*(s*t)))
    let c := crt3Scale (d:=d) ht 2
    let C := c*q
    prim3 (fun j : U3 d s t => kl2 ZMod.stdAddChar
      (((crt3U hd ht).symm j * v : (ZMod (d*(s*t)))ˣ):ZMod (d*(s*t)))) i =
        kl2PrimePrimitive ((i.1:ZMod d)*C.1) *
        kl2PrimePrimitive ((i.2.1:ZMod s)*C.2.1) *
        kl2PrimePrimitive ((i.2.2:ZMod t)*C.2.2) := by
  dsimp only
  let q := crt3R hd ht (v:ZMod (d*(s*t)))
  let c := crt3Scale (d:=d) ht 2
  let C := c*q
  let F : (ZMod d)ˣ → ℂ := fun u => kl2 ZMod.stdAddChar ((u:ZMod d)*C.1)
  let G : (ZMod s)ˣ → ℂ := fun u => kl2 ZMod.stdAddChar ((u:ZMod s)*C.2.1)
  let H : (ZMod t)ˣ → ℂ := fun u => kl2 ZMod.stdAddChar ((u:ZMod t)*C.2.2)
  have he :
      (fun j : U3 d s t => kl2 ZMod.stdAddChar
        (((crt3U hd ht).symm j * v : (ZMod (d*(s*t)))ˣ):ZMod (d*(s*t)))) =
          fun j => F j.1 * G j.2.1 * H j.2.2 := by
    funext j
    rw [kl2_crt3 hd ht]
    simp only [Units.val_mul,map_mul,crt3_coe,Prod.fst_mul,Prod.snd_mul]
    change
      kl2 ZMod.stdAddChar (c.1*((j.1:ZMod d)*q.1)) *
      (kl2 ZMod.stdAddChar (c.2.1*((j.2.1:ZMod s)*q.2.1)) *
       kl2 ZMod.stdAddChar (c.2.2*((j.2.2:ZMod t)*q.2.2))) =
        kl2 ZMod.stdAddChar ((j.1:ZMod d)*(c.1*q.1)) *
        kl2 ZMod.stdAddChar ((j.2.1:ZMod s)*(c.2.1*q.2.1)) *
        kl2 ZMod.stdAddChar ((j.2.2:ZMod t)*(c.2.2*q.2.2))
    rw [mul_assoc, mul_left_comm c.1, mul_left_comm c.2.1, mul_left_comm c.2.2]
  rw [he,prim3_separated]
  have hq : IsUnit q := (Units.isUnit v).map (crt3R hd ht)
  have hq1 : IsUnit q.1 := hq.map (RingHom.fst _ _)
  have hq2 : IsUnit q.2 := hq.map (RingHom.snd _ _)
  have hq21 : IsUnit q.2.1 := hq2.map (RingHom.fst _ _)
  have hq22 : IsUnit q.2.2 := hq2.map (RingHom.snd _ _)
  obtain ⟨hc1,hc2,hc3⟩ := crt3Scale_units (d:=d) ht hd 2
  have h1 : IsUnit C.1 := hc1.mul hq1
  have h2 : IsUnit C.2.1 := hc2.mul hq21
  have h3 : IsUnit C.2.2 := hc3.mul hq22
  exact congrArg₂ (· * ·)
    (congrArg₂ (· * ·) (centered_prime_kl2 C.1 h1 _) (centered_prime_kl2 C.2.1 h2 _))
    (centered_prime_kl2 C.2.2 h3 _)

#print axioms rank_change
#print axioms weighted_rank_change
#print axioms prime_unit_sum
#print axioms kl2_prime_unit_sum
#print axioms prim3_separated
#print axioms prim3_kills_local_constant
#print axioms kl2_crt
#print axioms kl3_crt
#print axioms projected_weighted_rank_change
#print axioms prim3_restore_omitted
#print axioms kl2_crt3
#print axioms kl3_crt3
#print axioms prim3_kl3_nonunit_atom
#print axioms first_box_primitive_rank_drop
#print axioms prim3_kl2_unit_product

end ThreePrimes

end GoldbachCollab.PrimitiveRankTwoCore
