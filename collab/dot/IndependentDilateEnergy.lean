
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Finset.Sigma
import Mathlib.Tactic.Ring

open Finset
namespace GoldbachCollab.IndependentDilateEnergy

def tally {X T : Type*} [DecidableEq T] (P : Finset X) (f : X → T) (t : T) : ℕ :=
  (P.filter fun x => f x = t).card

def count {X Y T : Type*} [DecidableEq T] (P : Finset X) (Q : Finset Y)
    (f : X → T) (g : Y → T) : ℕ :=
  ((P ×ˢ Q).filter fun z => f z.1 = g z.2).card

theorem count_sum {X Y T : Type*} [DecidableEq T] (P : Finset X) (Q : Finset Y)
    (f : X → T) (g : Y → T) (S : Finset T) (hS : ∀ p ∈ P, f p ∈ S) :
    count P Q f g = ∑ t ∈ S, tally P f t * tally Q g t := by
  unfold count
  rw [card_filter, sum_product]
  simp_rw [eq_comm (a := f _), ← card_filter]
  have hfold := (sum_fiberwise_of_maps_to hS (fun p => tally Q g (f p))).symm
  change (∑ x ∈ P, tally Q g (f x)) = _
  refine hfold.trans ?_
  apply sum_congr rfl
  intro t _
  calc
    _ = ∑ _ ∈ P with _ = t, tally Q g t := by
      apply sum_congr rfl
      intro p hp
      simp [(mem_filter.mp hp).2]
    _ = _ := by simp [tally, sum_const]

/-- Cauchy for collisions of two independent finite value tables. -/
theorem count_sq_bound {X Y T : Type*} [DecidableEq T] (P : Finset X) (Q : Finset Y)
    (f : X → T) (g : Y → T) :
    count P Q f g ^ 2 ≤ count P P f f * count Q Q g g := by
  let S := (P.image f) ∪ (Q.image g)
  have hf : ∀ x ∈ P, f x ∈ S := fun x hx =>
    mem_union_left _ (mem_image_of_mem _ hx)
  have hg : ∀ y ∈ Q, g y ∈ S := fun y hy =>
    mem_union_right _ (mem_image_of_mem _ hy)
  rw [count_sum P Q f g S hf, count_sum P P f f S hf, count_sum Q Q g g S hg]
  simp only [← pow_two]
  exact sum_mul_sq_le_sq_mul_sq S _ _

section Difference
variable {X Y G : Type*} [AddCommGroup G] [DecidableEq G]

def dif (f : X → G) (g : Y → G) : X × Y → G := fun z => f z.1-g z.2

private theorem difference_repair (P : Finset X) (Q : Finset Y) (f : X → G) (g : Y → G) :
    count (P ×ˢ Q) (P ×ˢ Q) (dif f g) (dif f g) =
      count (P ×ˢ P) (Q ×ˢ Q) (dif f f) (dif g g) := by
  let iso : ((X × Y) × (X × Y)) ≃ ((X × X) × (Y × Y)) := { 
    toFun z := ((z.1.1,z.2.1),(z.1.2,z.2.2))
    invFun z := ((z.1.1,z.2.1),(z.1.2,z.2.2))
    left_inv := fun ⟨⟨_,_⟩,⟨_,_⟩⟩ => rfl
    right_inv := fun ⟨⟨_,_⟩,⟨_,_⟩⟩ => rfl }
  unfold count
  apply card_equiv iso
  rintro ⟨⟨a,b⟩,⟨c,d⟩⟩
  rw [mem_filter, mem_filter]
  simp only [iso, Equiv.coe_fn_mk, dif, mem_product]
  constructor
  · rintro ⟨⟨⟨ha,hb⟩,⟨hc,hd⟩⟩,he⟩
    exact ⟨⟨⟨ha,hc⟩,⟨hb,hd⟩⟩, (sub_eq_sub_iff_sub_eq_sub.mp he)⟩
  · rintro ⟨⟨⟨ha,hc⟩,⟨hb,hd⟩⟩,he⟩
    exact ⟨⟨⟨ha,hb⟩,⟨hc,hd⟩⟩, (sub_eq_sub_iff_sub_eq_sub.mpr he)⟩

/-- A mixed pair-difference energy is at most E if both one-column
energies are at most E. Works even when the two supports differ. -/
theorem mixed_pair_bound (P : Finset X) (Q : Finset Y)
    (f : X → G) (g : Y → G) (E : ℕ)
    (hP : count (P ×ˢ P) (P ×ˢ P) (dif f f) (dif f f) ≤ E)
    (hQ : count (Q ×ˢ Q) (Q ×ˢ Q) (dif g g) (dif g g) ≤ E) :
    count (P ×ˢ Q) (P ×ˢ Q) (dif f g) (dif f g) ≤ E := by
  rw [difference_repair]
  apply (Nat.pow_le_pow_iff_left (by decide : 2 ≠ 0)).mp
  apply (count_sq_bound _ _ _ _).trans
  rw [pow_two]
  exact Nat.mul_le_mul hP hQ
end Difference


/-- An arbitrary choice of four columns with self-energy bounded by E. -/
theorem four_table_bound {X₁ X₂ X₃ X₄ G : Type*} [AddCommGroup G] [DecidableEq G]
    (P₁ : Finset X₁) (P₂ : Finset X₂) (P₃ : Finset X₃) (P₄ : Finset X₄)
    (f₁ : X₁ → G) (f₂ : X₂ → G) (f₃ : X₃ → G) (f₄ : X₄ → G) (E : ℕ)
    (h₁ : count (P₁ ×ˢ P₁) (P₁ ×ˢ P₁) (dif f₁ f₁) (dif f₁ f₁) ≤ E)
    (h₂ : count (P₂ ×ˢ P₂) (P₂ ×ˢ P₂) (dif f₂ f₂) (dif f₂ f₂) ≤ E)
    (h₃ : count (P₃ ×ˢ P₃) (P₃ ×ˢ P₃) (dif f₃ f₃) (dif f₃ f₃) ≤ E)
    (h₄ : count (P₄ ×ˢ P₄) (P₄ ×ˢ P₄) (dif f₄ f₄) (dif f₄ f₄) ≤ E) :
    count (P₁ ×ˢ P₂) (P₃ ×ˢ P₄) (dif f₁ f₂) (dif f₃ f₄) ≤ E := by
  apply (Nat.pow_le_pow_iff_left (by decide : 2 ≠ 0)).mp
  apply (count_sq_bound _ _ _ _).trans
  rw [pow_two]
  exact Nat.mul_le_mul (mixed_pair_bound P₁ P₂ f₁ f₂ E h₁ h₂)
    (mixed_pair_bound P₃ P₄ f₃ f₄ E h₃ h₄)

private def scaled {X : Type*} (k : ℚ) (f : X → ℚ) := fun x => k*f x

private theorem scale_self {X : Type*} (P : Finset X) (f : X → ℚ) (k : ℚ) (hk : k ≠ 0) :
    count (P ×ˢ P) (P ×ˢ P) (dif (scaled k f) (scaled k f)) (dif (scaled k f) (scaled k f)) =
      count (P ×ˢ P) (P ×ˢ P) (dif f f) (dif f f) := by
  unfold count
  congr 1
  apply filter_congr
  intro z _
  simp only [dif, scaled, ← mul_sub]
  exact ⟨mul_left_cancel₀ hk, congrArg _⟩

/-- Four distinct, independently chosen nonzero factors cost no extra
multiplicity in the reciprocal-energy comparison. The result is for
fixed factors, not for a union of the factor choices. -/
theorem independent_scales {X : Type*} (P : Finset X) (f : X → ℚ)
    (k₁ k₂ k₃ k₄ : ℚ) (h₁ : k₁ ≠ 0) (h₂ : k₂ ≠ 0) (h₃ : k₃ ≠ 0) (h₄ : k₄ ≠ 0) :
    count (P ×ˢ P) (P ×ˢ P)
      (dif (scaled k₁ f) (scaled k₂ f)) (dif (scaled k₃ f) (scaled k₄ f)) ≤
      count (P ×ˢ P) (P ×ˢ P) (dif f f) (dif f f) := by
  apply four_table_bound
  · exact (scale_self P f k₁ h₁).le
  · exact (scale_self P f k₂ h₂).le
  · exact (scale_self P f k₃ h₃).le
  · exact (scale_self P f k₄ h₄).le

#print axioms count_sum
#print axioms count_sq_bound
#print axioms difference_repair
#print axioms mixed_pair_bound
#print axioms four_table_bound
#print axioms independent_scales
end GoldbachCollab.IndependentDilateEnergy

