import PrimeRankThreeGram
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

open Finset
open scoped ComplexConjugate
namespace GoldbachCollab.TwistedRankThreeGram
open GoldbachCollab.PrimeRankThreeGram
variable {p : ℕ} [Fact p.Prime]

private noncomputable abbrev phase := (ZMod.stdAddChar (N := p))

private theorem conj_phase (x : ZMod p) : conj (phase x) = phase (-x) := by
  have hp : 0 < ringChar (ZMod p) := by rw [ZMod.ringChar_zmod_n]; exact (Fact.out : p.Prime).pos
  rw [AddChar.starComp_apply hp x, AddChar.inv_apply]

private theorem sum_phase (k : ZMod p) :
    (∑ x, phase (x*k)) = (if k=0 then (p:ℂ) else 0) := by
  rw [AddChar.sum_mulShift _ (ZMod.isPrimitive_stdAddChar p),ZMod.card]
  split_ifs <;> simp


/-- Complete affine Gram: unequal shifts leave a genuine additive twist.
Only the slope in the second argument needs to be nonzero here. -/
theorem twisted_fourier_gram (f g : ZMod p → ℂ) (a b c d omega : ZMod p) (hb : b ≠ 0) :
    (∑ h, (phase (omega*h)*Fourier f (a*h+c)) * conj (Fourier g (b*h+d))) =
      (p:ℂ) * ∑ x, f x * conj (g ((a*x+omega)/b)) * phase (c*x-d*((a*x+omega)/b)) := by
  let term := fun x y h => (phase (omega*h)*(f x * phase ((a*h+c)*x))) *
    (conj (g y)*conj (phase ((b*h+d)*y)))
  have hswap :
      (∑ h, (phase (omega*h)*Fourier f (a*h+c)) * conj (Fourier g (b*h+d))) =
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
        if y=(a*x+omega)/b then (p:ℂ) * (f x * conj (g y) * phase (c*x-d*y)) else 0 := by
    have ha : a*x-b*y+omega=0 ↔ y=(a*x+omega)/b := by
      rw [eq_div_iff hb]
      constructor
      · intro H
        linear_combination -H
      · intro H
        linear_combination -H
    calc
      _ = (f x*conj (g y)*phase (c*x-d*y))*(∑ h, phase (h*(a*x-b*y+omega))) := by
        rw [mul_sum]
        apply sum_congr rfl
        intro h _
        unfold term
        rw [conj_phase]
        have E : omega*h + (a*h+c)*x + -((b*h+d)*y) = c*x-d*y+h*(a*x-b*y+omega) := by ring
        calc
          _ = (f x*conj (g y)) * ((phase (omega*h)*phase ((a*h+c)*x))*phase (-((b*h+d)*y))) := by ring
          _ = _ := by
            rw [← AddChar.map_add_eq_mul, ← AddChar.map_add_eq_mul, E, AddChar.map_add_eq_mul]
            ring
      _ = _ := by
        rw [sum_phase]
        simp only [ha]
        split <;> ring
  simp_rw [hinner]
  simp

/-- Exact congruence-safe rank change with an additive completion frequency.
The excluded denominator is explicit. No estimate for the remaining
Mobius-twisted Kloosterman correlation is assumed. -/
theorem twisted_K3 (a b c d omega : ZMod p) (hb : b ≠ 0) :
    (∑ h, (phase (omega*h)*K3 (a*h+c)) * conj (K3 (b*h+d))) =
      (p:ℂ) * ∑ v, if v=0 ∨ a+omega*v=0 then 0 else
        K2 v * conj (K2 (b*v/(a+omega*v))) *
          phase ((c-a*d/b)*v⁻¹-d*omega/b) := by
  simp_rw [K3_transform]
  rw [twisted_fourier_gram _ _ a b c d omega hb]
  congr 1
  rw [← Equiv.sum_comp (Equiv.inv (ZMod p))
      (fun x => invK2 x * conj (invK2 ((a*x+omega)/b)) * phase (c*x-d*((a*x+omega)/b)))]
  apply sum_congr rfl
  intro v _
  change invK2 v⁻¹ * conj (invK2 ((a*v⁻¹+omega)/b)) *
    phase (c*v⁻¹-d*((a*v⁻¹+omega)/b)) = _
  by_cases hv : v=0
  · simp [hv,invK2]
  have h₁ : (a*v⁻¹+omega)/b = (a+omega*v)/(b*v) := by
    field_simp
  have h₂ : c*v⁻¹-d*((a*v⁻¹+omega)/b) = (c-a*d/b)*v⁻¹-d*omega/b := by
    simp only [div_eq_mul_inv]
    ring
  rw [h₂,h₁]
  have he : (a+omega*v)/(b*v)=0 ↔ a+omega*v=0 := by simp [div_eq_zero_iff,mul_ne_zero hb hv]
  simp only [invK2,inv_eq_zero,hv,ite_false,inv_inv,he,false_or]
  split
  · simp
  · rw [inv_div]

/-- On a complete shift period, imposing that both affine arguments remain
units removes at most two points. The overlap is explicitly returned when
the two omitted roots agree. -/
theorem two_affine_unit_omissions (F : ZMod p → ℂ) (a b c d : ZMod p)
    (ha : a ≠ 0) (hb : b ≠ 0) :
    let r₁ := -c/a
    let r₂ := -d/b
    (∑ x, if a*x+c=0 ∨ b*x+d=0 then 0 else F x) =
       (∑ x, F x)-F r₁-F r₂+(if r₁=r₂ then F r₁ else 0) := by
  dsimp only
  have h₁ (x : ZMod p) : a*x+c=0 ↔ x=-c/a := by
    rw [eq_div_iff ha]; constructor
    · intro h
      linear_combination h
    · intro h
      linear_combination h
  have h₂ (x : ZMod p) : b*x+d=0 ↔ x=-d/b := by
    rw [eq_div_iff hb]; constructor
    · intro h
      linear_combination h
    · intro h
      linear_combination h
  simp_rw [h₁,h₂]
  let s₁ := -c/a
  let s₂ := -d/b
  have he (x : ZMod p) :
      (if x=s₁ ∨ x=s₂ then (0:ℂ) else F x) =
        F x - (if x=s₁ then F x else 0) - (if x=s₂ then F x else 0) +
          (if x=s₁ ∧ x=s₂ then F x else 0) := by
    by_cases h1 : x=s₁ <;> by_cases h2 : x=s₂ <;> simp [h1,h2]
  change (∑ x, if x=s₁ ∨ x=s₂ then (0:ℂ) else F x) = _
  simp_rw [he,sum_add_distrib,sum_sub_distrib]
  have h (x : ZMod p) :
      (if x=s₁ ∧ x=s₂ then (F x:ℂ) else 0) =
        if x=s₁ then (if s₁=s₂ then F x else 0) else 0 := by
    by_cases h1 : x=s₁ <;> simp_all
  simp_rw [h,sum_ite_eq',mem_univ,ite_true]
  rfl

#print axioms twisted_fourier_gram
#print axioms twisted_K3
#print axioms two_affine_unit_omissions
end GoldbachCollab.TwistedRankThreeGram
