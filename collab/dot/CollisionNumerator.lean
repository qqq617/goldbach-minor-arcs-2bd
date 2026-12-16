
import Mathlib.Algebra.Field.ZMod
import Mathlib.Data.ZMod.Units
import Mathlib.NumberTheory.Divisors
import Mathlib.Data.Finset.Sigma
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace GoldbachCollab.CollisionNumerator
open Finset

/-- Numerators and denominators in actual order.  e₁−e₂−e₃+e₄ is the
collision sign convention. The dilate is absorbed in each numerator. -/
structure Quad (R : Type*) where
  q₁ : R
  q₂ : R
  q₃ : R
  q₄ : R
deriving DecidableEq

namespace Quad
def map {R S : Type*} (f : R → S) (q : Quad R) : Quad S :=
  ⟨f q.q₁, f q.q₂, f q.q₃, f q.q₄⟩

def prod {R : Type*} [Monoid R] (b : Quad R) : R := b.q₁*b.q₂*b.q₃*b.q₄

def num {R : Type*} [Ring R] (a b : Quad R) : R :=
  a.q₁*b.q₂*b.q₃*b.q₄ - a.q₂*b.q₁*b.q₃*b.q₄ -
  a.q₃*b.q₁*b.q₂*b.q₄ + a.q₄*b.q₁*b.q₂*b.q₃

def integralRel {R : Type*} [DivisionRing R] (a b : Quad R) : R :=
  a.q₁/b.q₁ - a.q₂/b.q₂ - a.q₃/b.q₃ + a.q₄/b.q₄

def dilate {R : Type*} [Mul R] (k k' : R) (g : Quad R) : Quad R :=
  ⟨k*g.q₁,k*g.q₂,k'*g.q₃,k'*g.q₄⟩

theorem map_num {R S : Type*} [Ring R] [Ring S] (f : R →+* S) (a b : Quad R) :
    (a.map f).num (b.map f) = f (a.num b) := by
  simp [map, num, map_sub, map_add, map_mul]

theorem clear_denoms {R : Type*} [Field R] (a b : Quad R)
    (h₁ : b.q₁ ≠ 0) (h₂ : b.q₂ ≠ 0) (h₃ : b.q₃ ≠ 0) (h₄ : b.q₄ ≠ 0) :
    a.integralRel b * b.prod = a.num b := by
  simp only [integralRel, num, prod, add_mul, sub_mul]
  have H (z p q r s : R) (hp : p ≠ 0) :
      z/p*(p*q*r*s) = z*q*r*s := by
    rw [← mul_assoc, ← mul_assoc, ← mul_assoc, div_mul_cancel₀ z hp]
  rw [H _ _ _ _ _ h₁]
  have hA : b.q₁*b.q₂*b.q₃*b.q₄ = b.q₂*b.q₁*b.q₃*b.q₄ := by ring
  have hB : b.q₁*b.q₂*b.q₃*b.q₄ = b.q₃*b.q₁*b.q₂*b.q₄ := by ring
  have hC : b.q₁*b.q₂*b.q₃*b.q₄ = b.q₄*b.q₁*b.q₂*b.q₃ := by ring
  rw [hA, H _ _ _ _ _ h₂, ← hA, hB, H _ _ _ _ _ h₃, ← hB, hC, H _ _ _ _ _ h₄]

theorem nonzero_num_iff {R : Type*} [Field R] (a b : Quad R)
    (h₁ : b.q₁ ≠ 0) (h₂ : b.q₂ ≠ 0) (h₃ : b.q₃ ≠ 0) (h₄ : b.q₄ ≠ 0) :
    a.num b ≠ 0 ↔ a.integralRel b ≠ 0 := by
  rw [← clear_denoms a b h₁ h₂ h₃ h₄, mul_ne_zero_iff]
  simp [prod, h₁, h₂, h₃, h₄]

/-- Work with the unreduced common-denominator numerator. No coprimality
between the four denominators themselves is needed. -/
theorem prime_dvd_num {p : ℕ} [Fact p.Prime] {a b : Quad ℤ}
    (hb : ∀ x ∈ ({b.q₁,b.q₂,b.q₃,b.q₄} : Finset ℤ), (x:ZMod p) ≠ 0)
    (h : (a.map (Int.castRingHom (ZMod p))).integralRel (b.map (Int.castRingHom (ZMod p))) = 0) :
    p ∣ (a.num b).natAbs := by
  let z := Int.castRingHom (ZMod p)
  have hc := clear_denoms (a.map z) (b.map z)
    (hb b.q₁ (by simp)) (hb b.q₂ (by simp)) (hb b.q₃ (by simp)) (hb b.q₄ (by simp))
  rw [h, zero_mul, map_num] at hc
  exact Int.natCast_dvd.mp ((ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp hc.symm)

theorem nonzero_num_rat {a b : Quad ℤ}
    (hb : ∀ x ∈ ({b.q₁,b.q₂,b.q₃,b.q₄} : Finset ℤ), x ≠ 0)
    (h : (a.map (Int.castRingHom ℚ)).integralRel (b.map (Int.castRingHom ℚ)) ≠ 0) :
    (a.num b).natAbs ≠ 0 := by
  let z := Int.castRingHom ℚ
  have hcast {x : ℤ} (hx : x ≠ 0) : (x:ℚ) ≠ 0 := Int.cast_ne_zero.mpr hx
  have hc := (nonzero_num_iff (a.map z) (b.map z)
    (hcast (hb b.q₁ (by simp))) (hcast (hb b.q₂ (by simp)))
    (hcast (hb b.q₃ (by simp))) (hcast (hb b.q₄ (by simp)))).mpr h
  rw [map_num] at hc
  exact (Int.natAbs_pos.mpr (Int.cast_ne_zero.mp hc)).ne'
end Quad


def signedDiff {R : Type*} [Ring R] (x : Quad R) (k k' : R) : R :=
  k*x.q₁ - k*x.q₂ - k'*x.q₃ + k'*x.q₄

def Dnum (k k' : ℤ) (g d : Quad ℤ) : ℤ := (Quad.dilate k k' g).num d
def Enum (k k' : ℤ) (l : Quad ℤ) : ℤ :=
  (Quad.dilate k k' ⟨1,1,1,1⟩).num l

private theorem restrict_sample {c p : ℕ} [Fact p.Prime] (hp : p ∣ c)
    (x : ZMod c) {g d : ℤ} (hd : (d:ZMod p) ≠ 0) (hx : x*d = g) :
    (ZMod.castHom hp (ZMod p)) x = (g:ZMod p)/d := by
  let f := ZMod.castHom hp (ZMod p)
  have h := congrArg f hx
  simp only [map_mul, map_intCast] at h
  exact (eq_div_iff hd).mpr h

private theorem restrict_diff {c p : ℕ} (hp : p ∣ c)
    (x : Quad (ZMod c)) (k k' : ℤ) (h : signedDiff x (k:ZMod c) k' = 0) :
    signedDiff (x.map (ZMod.castHom hp (ZMod p))) (k:ZMod p) k' = 0 := by
  have hx := congrArg (ZMod.castHom hp (ZMod p)) h
  simpa only [signedDiff, Quad.map, map_mul, map_sub, map_add, map_zero, map_intCast] using hx

/-- The r-coordinate of a collision forces r to divide the cleared numerator D.
The x variables are actual inverse samples, expressed as four congruences. -/
theorem r_dvd_Dnum {u r : ℕ} [Fact r.Prime] (k k' : ℤ) (g d : Quad ℤ)
    (x : Quad (ZMod (u*r)))
    (hd : ∀ z ∈ ({d.q₁,d.q₂,d.q₃,d.q₄} : Finset ℤ), (z:ZMod r) ≠ 0)
    (hx₁ : x.q₁*d.q₁=g.q₁) (hx₂ : x.q₂*d.q₂=g.q₂)
    (hx₃ : x.q₃*d.q₃=g.q₃) (hx₄ : x.q₄*d.q₄=g.q₄)
    (h : signedDiff x (k:ZMod (u*r)) k' = 0) :
    r ∣ (Dnum k k' g d).natAbs := by
  apply Quad.prime_dvd_num hd
  have hr : r ∣ u*r := dvd_mul_left _ _
  have H := restrict_diff hr x k k' h
  simp only [signedDiff, Quad.map] at H
  rw [restrict_sample hr _ (hd _ (by simp)) hx₁, restrict_sample hr _ (hd _ (by simp)) hx₂,
    restrict_sample hr _ (hd _ (by simp)) hx₃, restrict_sample hr _ (hd _ (by simp)) hx₄] at H
  simpa only [Quad.integralRel, Quad.map, Quad.dilate, map_mul, Int.coe_castRingHom, mul_div_assoc] using H

private theorem inverse_at_u {u : ℕ} [Fact u.Prime] {d g l : ℤ}
    (hd : (d:ZMod u) ≠ 0) (hl : (l:ZMod u) ≠ 0) (h : d+l*g = (u:ℤ)) :
    ((g:ZMod u)/d) = -((l:ZMod u)⁻¹) := by
  have hu := congrArg (Int.castRingHom (ZMod u)) h
  simp only [map_add, map_mul, map_natCast, ZMod.natCast_self] at hu
  field_simp
  linear_combination hu

/-- The u-coordinate of the same collision forces u to divide the
cleared reciprocal numerator E. The l_i may be negative. -/
theorem u_dvd_Enum {u r : ℕ} [Fact u.Prime] (k k' : ℤ) (g d l : Quad ℤ)
    (x : Quad (ZMod (u*r)))
    (hd : ∀ z ∈ ({d.q₁,d.q₂,d.q₃,d.q₄} : Finset ℤ), (z:ZMod u) ≠ 0)
    (hl : ∀ z ∈ ({l.q₁,l.q₂,l.q₃,l.q₄} : Finset ℤ), (z:ZMod u) ≠ 0)
    (hx₁ : x.q₁*d.q₁=g.q₁) (hx₂ : x.q₂*d.q₂=g.q₂)
    (hx₃ : x.q₃*d.q₃=g.q₃) (hx₄ : x.q₄*d.q₄=g.q₄)
    (he₁ : d.q₁+l.q₁*g.q₁=(u:ℤ)) (he₂ : d.q₂+l.q₂*g.q₂=(u:ℤ))
    (he₃ : d.q₃+l.q₃*g.q₃=(u:ℤ)) (he₄ : d.q₄+l.q₄*g.q₄=(u:ℤ))
    (h : signedDiff x (k:ZMod (u*r)) k' = 0) :
    u ∣ (Enum k k' l).natAbs := by
  apply Quad.prime_dvd_num hl
  have hu : u ∣ u*r := dvd_mul_right _ _
  have H := restrict_diff hu x k k' h
  simp only [signedDiff, Quad.map] at H
  rw [restrict_sample hu _ (hd _ (by simp)) hx₁, restrict_sample hu _ (hd _ (by simp)) hx₂,
    restrict_sample hu _ (hd _ (by simp)) hx₃, restrict_sample hu _ (hd _ (by simp)) hx₄,
    inverse_at_u (hd _ (by simp)) (hl _ (by simp)) he₁,
    inverse_at_u (hd _ (by simp)) (hl _ (by simp)) he₂,
    inverse_at_u (hd _ (by simp)) (hl _ (by simp)) he₃,
    inverse_at_u (hd _ (by simp)) (hl _ (by simp)) he₄] at H
  simp only [Quad.integralRel, Quad.map, Quad.dilate, mul_one, div_eq_mul_inv]
  linear_combination -H


section FiniteCounts
variable {X : Type*}

/-- The divisor localization keeps fibre dependence: after choosing u,
r divides D(x,u), not necessarily one fixed integer independent of u. -/
theorem double_divisor_fibres (actual : Finset (X × ℕ × ℕ))
    (base : Finset X) (E : X → ℕ) (D : X → ℕ → ℕ)
    (hX : ∀ z ∈ actual, z.1 ∈ base)
    (hE : ∀ z ∈ actual, E z.1 ≠ 0 ∧ z.2.1 ∣ E z.1)
    (hD : ∀ z ∈ actual, D z.1 z.2.1 ≠ 0 ∧ z.2.2 ∣ D z.1 z.2.1) :
    actual.card ≤ ∑ x ∈ base, ∑ u ∈ (E x).divisors, (D x u).divisors.card := by
  let S := base.sigma fun x => (E x).divisors.sigma fun u => (D x u).divisors
  have H : actual.card ≤ S.card := by
    apply card_le_card_of_injOn (fun z : X × ℕ × ℕ =>
      (⟨z.1, ⟨z.2.1,z.2.2⟩⟩ : Σ x : X, Σ _ : ℕ, ℕ))
    · intro z hz
      obtain ⟨hne, hdiv⟩ := hE z hz
      obtain ⟨hden, hDdvd⟩ := hD z hz
      exact mem_sigma.mpr ⟨hX z hz, mem_sigma.mpr
        ⟨Nat.mem_divisors.mpr ⟨hdiv,hne⟩, Nat.mem_divisors.mpr ⟨hDdvd,hden⟩⟩⟩
    · intro x _ y _ h
      exact congrArg (fun z : Σ _ : X, Σ _ : ℕ, ℕ => (z.1,z.2.1,z.2.2)) h
  simpa only [S, card_sigma] using H

/-- Insert uniform tau bounds only after deriving the exact divisor fibres. -/
theorem double_divisor_cap (actual : Finset (X × ℕ × ℕ))
    (base : Finset X) (E : X → ℕ) (D : X → ℕ → ℕ)
    (hX : ∀ z ∈ actual, z.1 ∈ base)
    (hE : ∀ z ∈ actual, E z.1 ≠ 0 ∧ z.2.1 ∣ E z.1)
    (hD : ∀ z ∈ actual, D z.1 z.2.1 ≠ 0 ∧ z.2.2 ∣ D z.1 z.2.1)
    (eCap dCap : ℕ) (he : ∀ x ∈ base, (E x).divisors.card ≤ eCap)
    (hd : ∀ x ∈ base, ∀ u ∈ (E x).divisors, (D x u).divisors.card ≤ dCap) :
    actual.card ≤ base.card * eCap * dCap := by
  apply (double_divisor_fibres actual base E D hX hE hD).trans
  calc
    _ ≤ ∑ _ ∈ base, eCap*dCap := by
      apply sum_le_sum
      intro x hx
      calc
        _ ≤ ∑ _ ∈ (E x).divisors, dCap := sum_le_sum (hd x hx)
        _ = (E x).divisors.card*dCap := by simp
        _ ≤ _ := Nat.mul_le_mul_right _ (he x hx)
    _ = _ := by simp [mul_assoc]

/-- When E=0, keep all admissible u in the base label and use one divisor
fibre only. Typically X then packages (u,l₁,...,l₄,g₁,...,g₄,k,k'). -/
theorem one_divisor_fibre (actual : Finset (X × ℕ)) (base : Finset X)
    (D : X → ℕ) (hX : ∀ z ∈ actual, z.1 ∈ base)
    (hD : ∀ z ∈ actual, D z.1 ≠ 0 ∧ z.2 ∣ D z.1) :
    actual.card ≤ ∑ x ∈ base, (D x).divisors.card := by
  let S := base.sigma fun x => (D x).divisors
  have H : actual.card ≤ S.card := by
    apply card_le_card_of_injOn (fun z : X × ℕ => (⟨z.1,z.2⟩ : Σ _ : X, ℕ))
    · intro z hz
      exact mem_sigma.mpr ⟨hX z hz, Nat.mem_divisors.mpr ⟨(hD z hz).2,(hD z hz).1⟩⟩
    · intro x _ y _ h
      exact congrArg (fun z : Σ _ : X, ℕ => (z.1,z.2)) h
  simpa only [S, card_sigma] using H
end FiniteCounts

#print axioms Quad.clear_denoms
#print axioms Quad.nonzero_num_iff
#print axioms Quad.prime_dvd_num
#print axioms Quad.nonzero_num_rat
#print axioms r_dvd_Dnum
#print axioms u_dvd_Enum
#print axioms double_divisor_fibres
#print axioms double_divisor_cap
#print axioms one_divisor_fibre

end GoldbachCollab.CollisionNumerator

