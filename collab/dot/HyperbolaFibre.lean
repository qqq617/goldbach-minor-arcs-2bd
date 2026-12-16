import Mathlib.Tactic.FieldSimp

import Mathlib.Algebra.Field.ZMod
import Mathlib.Data.Int.ModEq
import Mathlib.Data.ZMod.Units
import Mathlib.NumberTheory.Divisors
import Mathlib.Data.Int.Interval
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

open Finset
namespace GoldbachCollab.HyperbolaFibre

variable {R : Type*} [CommRing R]

def mixed (y l m k k' : R) := y*l*m+k*m-k'*l
def rowCoeff (u y l k : R) := -u*(y*l+k)
def colCoeff (u y m k' : R) := u*(k'-y*m)
def constant (u y : R) := -y*u^2

/-- The determinant of the bilinear fibre never vanishes in the
r-coordinate when u and the two stretch factors are units. -/
theorem determinant (u y l m k k' : R) :
    rowCoeff u y l k * colCoeff u y m k' +
      mixed y l m k k' * constant u y = -(u^2*k*k') := by
  simp only [rowCoeff, colCoeff, mixed, constant]
  ring

theorem bilinear_of_cross {u y l m k k' g h : R}
    (e : y*(u-l*g)*(u-m*h) = k*g*(u-m*h)-k'*h*(u-l*g)) :
    mixed y l m k k'*g*h + rowCoeff u y l k*g +
      colCoeff u y m k'*h = constant u y := by
  simp only [mixed, rowCoeff, colCoeff, constant]
  linear_combination e

/-- Degenerate mixed coefficient: the r-fibre is then a proportionality
of the two genuine prime denominators, not a modular hyperbola. -/
theorem singular_rule {u y l m k k' g h : R}
    (e : y*(u-l*g)*(u-m*h) = k*g*(u-m*h)-k'*h*(u-l*g))
    (hc : mixed y l m k k'=0) :
    u*(k'*l*(u-l*g)-k*m*(u-m*h)) = 0 := by
  have he := bilinear_of_cross e
  rw [hc, zero_mul, zero_mul, zero_add] at he
  simp only [mixed] at hc
  simp only [rowCoeff, colCoeff, constant] at he
  linear_combination l*m*he-u*(u-l*g-m*h)*hc

/-- Rectangular fibre proof works over every field; its normal form
carries a nonzero determinant, not just a generic-rank assumption. -/
theorem regular_normal {K : Type*} [Field K] {u y l m k k' g h : K}
    (hu : u ≠ 0) (hk : k ≠ 0) (hk' : k' ≠ 0)
    (hc : mixed y l m k k' ≠ 0)
    (e : y*(u-l*g)*(u-m*h) = k*g*(u-m*h)-k'*h*(u-l*g)) :
    let a := rowCoeff u y l k / mixed y l m k k'
    let b := colCoeff u y m k' / mixed y l m k k'
    let d := constant u y / mixed y l m k k'
    g*h+a*g+b*h=d ∧ a*b+d ≠ 0 := by
  dsimp only
  have he := bilinear_of_cross e
  constructor
  · field_simp
    linear_combination he
  · intro hz
    field_simp at hz
    have hdet := determinant u y l m k k'
    have hn : -(u^2*k*k') ≠ 0 := neg_ne_zero.mpr (mul_ne_zero (mul_ne_zero (pow_ne_zero _ hu) hk) hk')
    apply hn
    rw [← hdet]
    linear_combination hz

/-- Short bilinear congruence becomes an exact product factorization. -/
theorem lift_factor (t a b M x y : ℤ) (h : t*x*y+a*x+b*y=M) :
    (t*x+b)*(t*y+a)=t*M+a*b := by linear_combination t*h

/-- A common exact lift cannot have zero product: the modular determinant
was nonzero and the clearing multiplier is invertible. -/
theorem lift_product_nonzero {r : ℕ} [Fact r.Prime] {A B C : ZMod r}
    (det : A*B+C ≠ 0) (t a b M : ℤ) (ht : (t:ZMod r) ≠ 0)
    (ha : (a:ZMod r)=(t:ZMod r)*A) (hb : (b:ZMod r)=(t:ZMod r)*B)
    (hM : (M:ZMod r)=(t:ZMod r)*C) :
    t*M+a*b ≠ 0 := by
  intro h
  have hmod := congrArg (Int.castRingHom (ZMod r)) h
  simp only [map_add,map_mul,map_zero,Int.coe_castRingHom, ha,hb,hM] at hmod
  have he : (t:ZMod r)^2*(A*B+C)=0 := by linear_combination hmod
  exact det ((mul_eq_zero.mp he).resolve_left (pow_ne_zero _ ht))


private def form (t a b x y : ℤ) := t*x*y+a*x+b*y

private theorem small_eq {r : ℕ} {x y : ℤ}
    (h : (x:ZMod r) = (y:ZMod r)) (hsmall : (x-y).natAbs < r) : x = y := by
  by_contra hne
  have hd : (r:ℤ) ∣ x-y := by
    apply (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp
    simp [Int.cast_sub,h]
  exact (not_le_of_gt hsmall) (Nat.le_of_dvd
    (Int.natAbs_pos.mpr (sub_ne_zero.mpr hne)) (Int.natCast_dvd.mp hd))

/-- At a fixed exact lift there is at most one solution per signed divisor.
This accounts for negative coefficients and signed factors. -/
theorem lift_card (W : Finset (ℤ × ℤ)) (t a b M : ℤ) (ht : t ≠ 0)
    (hN : t*M+a*b ≠ 0) (hform : ∀ z ∈ W, form t a b z.1 z.2 = M) :
    W.card ≤ 2*(t*M+a*b).natAbs.divisors.card := by
  have hprod (z : ℤ × ℤ) (hz : z ∈ W) := lift_factor t a b M z.1 z.2 (hform z hz)
  have hc : W.card ≤ (Int.divisors (t*M+a*b)).card := by
    apply card_le_card_of_injOn (fun z => t*z.1+b)
    · intro z hz
      exact Int.mem_divisors.mpr ⟨⟨_,(hprod z hz).symm⟩,hN⟩
    · intro z hz w hw h
      change t*z.1+b=t*w.1+b at h
      have ha := hprod z hz
      have hb := hprod w hw
      have hfirst : t*z.1+b ≠ 0 := by
        intro h0
        exact hN (by simpa [h0] using ha.symm)
      have e₁ := mul_left_cancel₀ ht (add_right_cancel h)
      rw [← h] at hb
      have e₂ := mul_left_cancel₀ ht (add_right_cancel (mul_left_cancel₀ hfirst (ha.trans hb.symm)))
      exact Prod.ext e₁ e₂
  simpa only [Int.divisors, card_disjUnion, card_map, ← two_mul] using hc

/-- All points in the short strip share one integer lift. The assumptions
are exactly the ones supplied by simultaneous approximation: the
representatives of tA and tB are a,b and all txy+ax+by have |.|≤B₀. -/
theorem short_fibre_to_divisors {r : ℕ} [Fact r.Prime] {A B C : ZMod r}
    (W : Finset (ℤ × ℤ)) (t a b : ℤ) (B₀ : ℕ)
    (det : A*B+C ≠ 0) (ht : (t:ZMod r) ≠ 0)
    (ha : (a:ZMod r)=(t:ZMod r)*A) (hb : (b:ZMod r)=(t:ZMod r)*B)
    (short : 2*B₀ < r) (hsize : ∀ z ∈ W, (form t a b z.1 z.2).natAbs ≤ B₀)
    (hW : ∀ z ∈ W, (z.1:ZMod r)*z.2 + A*z.1 + B*z.2=C) :
    W = ∅ ∨ ∃ M : ℤ, M.natAbs ≤ B₀ ∧ t*M+a*b ≠ 0 ∧
      W.card ≤ 2*(t*M+a*b).natAbs.divisors.card := by
  by_cases h0 : W = ∅
  · exact Or.inl h0
  right
  have hshift (z : ℤ × ℤ) (hz : z ∈ W) : ((form t a b z.1 z.2 : ℤ):ZMod r)=(t:ZMod r)*C := by
    simp only [form, Int.cast_mul, Int.cast_add, ha,hb]
    linear_combination (t:ZMod r)*(hW z hz)
  obtain ⟨z,hz⟩ := nonempty_iff_ne_empty.mpr h0
  let M := form t a b z.1 z.2
  have hn := lift_product_nonzero det t a b M ht ha hb (hshift z hz)
  have htZ : t ≠ 0 := by intro h; exact ht (by simp [h])
  refine ⟨M,hsize z hz,hn,lift_card W t a b M htZ hn ?_⟩
  intro w hw
  apply small_eq ((hshift w hw).trans (hshift z hz).symm)
  have h := Int.natAbs_sub_le (form t a b w.1 w.2) M
  have h1 := hsize z hz
  have h2 := hsize w hw
  dsimp only [M] at *
  omega



private theorem one_bucket {r Q a b : ℕ} (hr : 0 < r)
    (hs : a*Q/r=b*Q/r) : ((a:ℤ)-b).natAbs * Q < r := by
  have ha := Nat.mod_add_div (a*Q) r
  have hb := Nat.mod_add_div (b*Q) r
  rw [hs] at ha
  have ea : ((a*Q%r:ℕ):ℤ)+(r:ℤ)*(b*Q/r:ℕ)=a*Q := by exact_mod_cast ha
  have eb : ((b*Q%r:ℕ):ℤ)+(r:ℤ)*(b*Q/r:ℕ)=b*Q := by exact_mod_cast hb
  have he : ((a:ℤ)-b)*Q=((a*Q%r:ℕ):ℤ)-(b*Q%r:ℕ) := by linear_combination ea.symm+eb
  have hsmall : (((a*Q%r:ℕ):ℤ)-(b*Q%r:ℕ)).natAbs < r := by
    have h₁ := Nat.mod_lt (a*Q) hr
    have h₂ := Nat.mod_lt (b*Q) hr
    omega
  rw [← he, Int.natAbs_mul, Int.natAbs_natCast] at hsmall
  exact hsmall

/-- Elementary simultaneous approximation by Q²+1 points in Q² cells.
The returned t can be negative; its nonzeroness modulo r is certified. -/
theorem two_coord_dirichlet {r Q : ℕ} (hQ : 0 < Q) (hs : Q^2 < r)
    (A B : ZMod r) :
    ∃ t a b : ℤ, t.natAbs ≤ Q^2 ∧ (t:ZMod r) ≠ 0 ∧
      a.natAbs*Q < r ∧ b.natAbs*Q < r ∧
      (a:ZMod r)=(t:ZMod r)*A ∧ (b:ZMod r)=(t:ZMod r)*B := by
  have hr : 0 < r := Nat.zero_lt_of_lt hs
  have : NeZero r := ⟨hr.ne'⟩
  let V (z : ZMod r) (i : Fin (Q^2+1)) := ((i.val:ZMod r)*z).val
  have small (z : ZMod r) (i : Fin (Q^2+1)) : V z i*Q/r < Q := by
    apply Nat.div_lt_of_lt_mul
    exact Nat.mul_lt_mul_of_pos_right (ZMod.val_lt _) hQ
  let cell (i : Fin (Q^2+1)) : Fin Q × Fin Q :=
    (⟨V A i*Q/r,small A i⟩,⟨V B i*Q/r,small B i⟩)
  have hn : ¬ Function.Injective cell := by
    apply Fintype.not_injective_of_card_lt
    simp [pow_two]
  simp only [Function.Injective, not_forall] at hn
  obtain ⟨i,j,hcell,hne⟩ := hn
  have hA : V A i*Q/r=V A j*Q/r := congrArg (fun z => z.1.val) hcell
  have hB : V B i*Q/r=V B j*Q/r := congrArg (fun z => z.2.val) hcell
  let t : ℤ := (i.val:ℤ)-j.val
  have hz : t ≠ 0 := sub_ne_zero.mpr (fun h => hne (Fin.ext (Int.natCast_inj.mp h)))
  have ht : t.natAbs ≤ Q^2 := by
    have h₁ := i.isLt
    have h₂ := j.isLt
    dsimp only [t]
    omega
  have htnz : (t:ZMod r) ≠ 0 := by
    intro hh
    exact hz (small_eq (by simpa using hh) (by simpa using ht.trans_lt hs))
  have hV (z : ZMod r) : (((V z i:ℤ)-(V z j:ℤ)):ZMod r)=(t:ZMod r)*z := by
    simp only [V, t, Int.cast_sub, Int.cast_natCast, ZMod.natCast_zmod_val]
    ring
  exact ⟨t,(V A i:ℤ)-V A j,(V B i:ℤ)-V B j,ht,htnz,
    one_bucket hr hA,one_bucket hr hB,by simpa only [Int.cast_sub] using hV A,by simpa only [Int.cast_sub] using hV B⟩

/-- Explicit finite small-hyperbola count, with quantitative cell width
and input domain hypotheses. Standard divisor bounds may be inserted
after this statement. -/
theorem short_hyperbola {r Q F : ℕ} [Fact r.Prime] {A B C : ZMod r}
    (W : Finset (ℤ × ℤ)) (hQ : 0 < Q) (hs : Q^2 < r)
    (hshort : 2*(Q^2*F*F+(r/Q)*F+(r/Q)*F) < r)
    (hnz : A*B+C ≠ 0)
    (hbox : ∀ z ∈ W, z.1.natAbs ≤ F ∧ z.2.natAbs ≤ F)
    (hW : ∀ z ∈ W, (z.1:ZMod r)*z.2+A*z.1+B*z.2=C) :
    W = ∅ ∨ ∃ n : ℕ, 0 < n ∧ n ≤ 2*r^2 ∧ W.card ≤ 2*n.divisors.card := by
  obtain ⟨t,a,b,ht,htn,ha,hb,ha',hb'⟩ := two_coord_dirichlet hQ hs A B
  have ha0 := (Nat.le_div_iff_mul_le hQ).mpr ha.le
  have hb0 := (Nat.le_div_iff_mul_le hQ).mpr hb.le
  let Bound := Q^2*F*F+(r/Q)*F+(r/Q)*F
  have hsize (z : ℤ × ℤ) (hz : z ∈ W) : (form t a b z.1 z.2).natAbs ≤ Bound := by
    obtain ⟨hf,hg⟩ := hbox z hz
    unfold form Bound
    calc
      _ ≤ (t*z.1*z.2+a*z.1).natAbs+(b*z.2).natAbs := Int.natAbs_add_le _ _
      _ ≤ ((t*z.1*z.2).natAbs+(a*z.1).natAbs)+(b*z.2).natAbs :=
        Nat.add_le_add_right (Int.natAbs_add_le _ _) _
      _ ≤ _ := by
        simp only [Int.natAbs_mul]
        exact Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul (Nat.mul_le_mul ht hf) hg)
          (Nat.mul_le_mul ha0 hf)) (Nat.mul_le_mul hb0 hg)
  rcases short_fibre_to_divisors W t a b Bound hnz htn ha' hb' hshort hsize hW with h | h
  · exact Or.inl h
  · clear hW
    obtain ⟨M,hM,hne,hcount⟩ := h
    have hm : M.natAbs ≤ r := hM.trans (show Bound ≤ r by omega)
    have har : a.natAbs ≤ r := ha0.trans (Nat.div_le_self ..)
    have hbr : b.natAbs ≤ r := hb0.trans (Nat.div_le_self ..)
    refine Or.inr ⟨_, Int.natAbs_pos.mpr hne,?_,hcount⟩
    calc
      _ ≤ (t*M).natAbs+(a*b).natAbs := Int.natAbs_add_le _ _
      _ ≤ r*r+r*r := by
        simp only [Int.natAbs_mul]
        exact Nat.add_le_add (Nat.mul_le_mul (ht.trans hs.le) hm) (Nat.mul_le_mul har hbr)
      _ = _ := by ring

/-- A simple explicit sufficient condition for the first-box interval. -/
theorem short_hyperbola_concrete {r F : ℕ} [Fact r.Prime] {A B C : ZMod r}
    (W : Finset (ℤ × ℤ)) (hF : 0 < F) (hr : 2048*F^4 < r)
    (hnz : A*B+C ≠ 0)
    (hbox : ∀ z ∈ W, z.1.natAbs ≤ F ∧ z.2.natAbs ≤ F)
    (hW : ∀ z ∈ W, (z.1:ZMod r)*z.2+A*z.1+B*z.2=C) :
    W = ∅ ∨ ∃ n : ℕ, 0 < n ∧ n ≤ 2*r^2 ∧ W.card ≤ 2*n.divisors.card := by
  let Q := 16*F
  have hQ := Nat.mul_pos (by decide : 0 < 16) hF
  have h₁ : 8*(Q^2*F*F) < r := by
    have he : 8*(Q^2*F*F) = 2048*F^4 := by unfold Q; ring
    rwa [he]
  have h₂ : 16*((r/Q)*F) ≤ r := by
    rw [show 16*((r/Q)*F)=(r/Q)*Q from by unfold Q; ring]
    exact Nat.div_mul_le_self .. 
  have hs : Q^2 < r := by
    apply lt_of_le_of_lt _ h₁
    have hf₁ : 1 ≤ F := hF
    have hm : Q^2 ≤ Q^2*F := by simpa only [mul_one] using Nat.mul_le_mul_left (Q^2) hf₁
    have hm' : Q^2*F ≤ Q^2*F*F := by simpa only [mul_one] using Nat.mul_le_mul_left (Q^2*F) hf₁
    exact (hm.trans hm').trans (Nat.le_mul_of_pos_left _ (by decide))
  exact short_hyperbola (Q := Q) W hQ hs (by omega) hnz hbox hW


/-- Final quantitative per-row bound with the actual inverse sample cross
equation. Repeated signed g values are already disallowed by set indexing. -/
theorem regular_sample_card {r F : ℕ} [Fact r.Prime] {u y l m k k' : ZMod r}
    (W : Finset (ℤ × ℤ)) (hF : 0 < F) (hr : 2048*F^4 < r)
    (hu : u ≠ 0) (hk : k ≠ 0) (hk' : k' ≠ 0) (hc : mixed y l m k k' ≠ 0)
    (hbox : ∀ z ∈ W, z.1.natAbs ≤ F ∧ z.2.natAbs ≤ F)
    (hW : ∀ z ∈ W, y*(u-l*z.1)*(u-m*z.2)=k*z.1*(u-m*z.2)-k'*z.2*(u-l*z.1)) :
    W = ∅ ∨ ∃ n : ℕ, 0 < n ∧ n ≤ 2*r^2 ∧ W.card ≤ 2*n.divisors.card := by
  by_cases he : W = ∅
  · exact Or.inl he
  obtain ⟨z,hz⟩ := nonempty_iff_ne_empty.mpr he
  let a := rowCoeff u y l k / mixed y l m k k'
  let b := colCoeff u y m k' / mixed y l m k k'
  let d := constant u y / mixed y l m k k'
  have hd : a*b+d ≠ 0 := (regular_normal hu hk hk' hc (hW z hz)).2
  exact short_hyperbola_concrete W hF hr hd hbox fun w hw =>
    (regular_normal hu hk hk' hc (hW w hw)).1

/-- The singular numerator is genuinely nonzero for distinct large prime
denominators d,e and smaller nonzero b. The sign of b is unrestricted. -/
theorem signed_prime_cross_nonzero {d e : ℕ} (dp : d.Prime) (ep : e.Prime) (hne : d ≠ e)
    {a b : ℤ} (hb : b ≠ 0) (hsmall : b.natAbs < d) :
    a*d - b*e ≠ 0 := by
  intro hh
  have : Fact d.Prime := ⟨dp⟩
  have h := congrArg (Int.castRingHom (ZMod d)) (sub_eq_zero.mp hh)
  simp only [map_mul,map_natCast,ZMod.natCast_self,mul_zero] at h
  have he : (e:ZMod d) ≠ 0 := by
    intro he
    exact hne (((Nat.dvd_prime ep).mp ((ZMod.natCast_eq_zero_iff _ _).mp he)).resolve_left dp.ne_one)
  have hzero : (b:ZMod d)=0 := (mul_eq_zero.mp h.symm).resolve_right he
  exact hb (small_eq (y := 0) (by simpa only [Int.cast_zero] using hzero) (by simpa using hsmall))

#print axioms determinant
#print axioms bilinear_of_cross
#print axioms singular_rule
#print axioms regular_normal
#print axioms lift_factor
#print axioms lift_product_nonzero
#print axioms lift_card
#print axioms short_fibre_to_divisors
#print axioms two_coord_dirichlet
#print axioms short_hyperbola
#print axioms short_hyperbola_concrete
#print axioms regular_sample_card
#print axioms signed_prime_cross_nonzero

end GoldbachCollab.HyperbolaFibre
