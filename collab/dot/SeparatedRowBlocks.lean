
import Mathlib.Algebra.Field.ZMod
import Mathlib.Analysis.SpecialFunctions.Complex.CircleAddChar
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
open scoped ComplexConjugate
namespace GoldbachCollab.SeparatedRowBlocks

def numerator {R : Type*} [CommRing R] (u l g h z : R) :=
  u*(g-h)-z*(u-l*g)*(u-l*h)

/-- The numerator of the short spacing condition, without an assumption
that the two representatives lie on the same side of zero. -/
theorem spacing_num_dvd {r : ℕ} (u l g h z : ℤ) (x y : ZMod r)
    (hx : x*((u:ZMod r)-l*g)=g) (hy : y*((u:ZMod r)-l*h)=h)
    (hd : x-y=(z:ZMod r)) : r ∣ (numerator u l g h z).natAbs := by
  apply Int.natCast_dvd.mp
  apply (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp
  simp only [numerator, Int.cast_sub, Int.cast_mul]
  linear_combination ((u:ZMod r)-l*g)*((u:ZMod r)-l*h)*hd -
    ((u:ZMod r)-l*h)*hx + ((u:ZMod r)-l*g)*hy

theorem spacing_num_ne {u l g h z : ℤ} (hz : z ≠ 0)
    (hs : (u*(g-h)).natAbs < ((u-l*g)*(u-l*h)).natAbs) :
    numerator u l g h z ≠ 0 := by
  intro he
  have he' := congrArg Int.natAbs (sub_eq_zero.mp he)
  rw [mul_assoc, Int.natAbs_mul z] at he'
  have h₁ : 1 ≤ z.natAbs := Int.natAbs_pos.mpr hz
  have h₂ := Nat.mul_le_mul_right (((u-l*g)*(u-l*h)).natAbs) h₁
  rw [one_mul] at h₂
  exact (not_le_of_gt hs) (h₂.trans_eq he'.symm)

/-- A row/column Schur bound for arbitrarily signed block masks. -/
theorem block_schur {I J : Type*} (P : Finset I) (Q : Finset J)
    (U : I → ℂ) (V : J → ℂ) (Theta : I → J → ℂ) (D : ℝ)
    (hr : ∀ i ∈ P, ∑ j ∈ Q, ‖Theta i j‖ ≤ D)
    (hc : ∀ j ∈ Q, ∑ i ∈ P, ‖Theta i j‖ ≤ D) :
    ‖∑ i ∈ P, ∑ j ∈ Q, Theta i j * U i * conj (V j)‖ ≤
      (D/2) * ((∑ i ∈ P, ‖U i‖^2) + ∑ j ∈ Q, ‖V j‖^2) := by
  calc
    _ ≤ ∑ i ∈ P, ∑ j ∈ Q, ‖Theta i j‖*‖U i‖*‖V j‖ := by
      apply (norm_sum_le P _).trans

      exact sum_le_sum fun i _ => by
        simpa only [Complex.norm_mul, Complex.norm_conj] using
          norm_sum_le Q (fun j => Theta i j * U i * conj (V j))
    _ ≤ ∑ i ∈ P, ∑ j ∈ Q, ‖Theta i j‖ *
        ((‖U i‖^2+‖V j‖^2)/2) := by
      apply sum_le_sum
      intro i _
      apply sum_le_sum
      intro j _
      rw [mul_assoc]
      apply mul_le_mul_of_nonneg_left _ (norm_nonneg _)
      nlinarith [sq_nonneg (‖U i‖-‖V j‖)]
    _ = ((∑ i ∈ P, ‖U i‖^2 * ∑ j ∈ Q, ‖Theta i j‖) +
        ∑ j ∈ Q, ‖V j‖^2 * ∑ i ∈ P, ‖Theta i j‖)/2 := by
      simp_rw [← mul_div_assoc, mul_add, ← sum_div, sum_add_distrib]
      congr 2
      · simp_rw [mul_comm (‖Theta _ _‖), ← mul_sum]
      · rw [sum_comm]
        simp_rw [mul_comm (‖Theta _ _‖), ← mul_sum]
    _ ≤ _ := by
      rw [div_mul_eq_mul_div]
      apply div_le_div_of_nonneg_right _ (by norm_num)
      rw [mul_add, mul_sum, mul_sum]
      apply add_le_add
      · apply sum_le_sum
        intro i hi
        rw [mul_comm D]
        exact mul_le_mul_of_nonneg_left (hr i hi) (sq_nonneg _)
      · apply sum_le_sum
        intro j hj
        rw [mul_comm D]
        exact mul_le_mul_of_nonneg_left (hc j hj) (sq_nonneg _)


/-- Pointwise mask rows and columns may depend on the two sample indices.
The interval decompositions underlying U and V must be chosen before
summing over the two sample indices. -/
theorem row_pair_schur {X Y I J : Type*} (G : Finset X) (G' : Finset Y)
    (P : Finset I) (Q : Finset J) (U : X → I → ℂ) (V : Y → J → ℂ)
    (Theta : X → Y → I → J → ℂ) (D : ℝ) (hD : 0 ≤ D) (F : ℕ)
    (hG : G.card ≤ F) (hG' : G'.card ≤ F)
    (hr : ∀ g ∈ G, ∀ h ∈ G', ∀ i ∈ P, ∑ j ∈ Q, ‖Theta g h i j‖ ≤ D)
    (hc : ∀ g ∈ G, ∀ h ∈ G', ∀ j ∈ Q, ∑ i ∈ P, ‖Theta g h i j‖ ≤ D) :
    (∑ g ∈ G, ∑ h ∈ G', ‖∑ i ∈ P, ∑ j ∈ Q,
      Theta g h i j * U g i * conj (V h j)‖) ≤
        (D*(F:ℝ)/2) *
          ((∑ g ∈ G, ∑ i ∈ P, ‖U g i‖^2) + ∑ h ∈ G', ∑ j ∈ Q, ‖V h j‖^2) := by
  let s := fun g => ∑ i ∈ P, ‖U g i‖^2
  let t := fun h => ∑ j ∈ Q, ‖V h j‖^2
  have hs (g : X) : 0 ≤ s g := sum_nonneg fun _ _ => sq_nonneg _
  have ht (h : Y) : 0 ≤ t h := sum_nonneg fun _ _ => sq_nonneg _
  calc
    _ ≤ ∑ g ∈ G, ∑ h ∈ G', (D/2)*(s g+t h) := by
      exact sum_le_sum fun g hg => sum_le_sum fun h hh =>
        block_schur P Q (U g) (V h) (Theta g h) D (hr g hg h hh) (hc g hg h hh)
    _ = (D/2) * ((G'.card:ℝ)*(∑ g ∈ G, s g) + (G.card:ℝ)*∑ h ∈ G', t h) := by
      simp_rw [← mul_sum, sum_add_distrib, sum_const, nsmul_eq_mul, ← mul_sum]
    _ ≤ _ := by
      have hf : D*(F:ℝ)/2=(D/2)*F := by ring
      rw [hf, mul_assoc]
      apply mul_le_mul_of_nonneg_left _ (div_nonneg hD (by norm_num))
      rw [mul_add]
      exact add_le_add
        (mul_le_mul_of_nonneg_right (by exact_mod_cast hG') (sum_nonneg fun g _ => hs g))
        (mul_le_mul_of_nonneg_right (by exact_mod_cast hG) (sum_nonneg fun h _ => ht h))


/-- Spacing in the exact CRT phase coordinate A·(u⁻¹)·x, so no separation
is asserted to be preserved by an arbitrary unit scaling. -/
theorem actual_phase_spacing_dvd {r : ℕ} [Fact r.Prime]
    (A u l g h z : ℤ) (x y : ZMod r) (hu : (u:ZMod r) ≠ 0)
    (hx : x*((u:ZMod r)-l*g)=g) (hy : y*((u:ZMod r)-l*h)=h)
    (hd : (A:ZMod r)*(x-y)=(u:ZMod r)*z) :
    r ∣ (A*(g-h)-z*(u-l*g)*(u-l*h)).natAbs := by
  apply Int.natCast_dvd.mp
  apply (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp
  simp only [Int.cast_sub,Int.cast_mul]
  apply mul_left_cancel₀ hu
  rw [mul_zero]
  linear_combination ((u:ZMod r)-l*g)*((u:ZMod r)-l*h)*hd -
    (A:ZMod r)*((u:ZMod r)-l*h)*hx + (A:ZMod r)*((u:ZMod r)-l*g)*hy

theorem actual_phase_spacing_nonzero {A d : ℕ} {u l g h z : ℤ}
    (hd : (d:ℤ)=u-l*g) (hA : d.Coprime A) (hne : g ≠ h)
    (hsmall : (g-h).natAbs < d) :
    (A:ℤ)*(g-h)-z*(u-l*g)*(u-l*h) ≠ 0 := by
  intro he
  have h : (d:ℤ) ∣ (A:ℤ)*(g-h) :=
    ⟨z*(u-l*h),by rw [sub_eq_zero.mp he,hd]; ring⟩
  rw [Int.natCast_dvd,Int.natAbs_mul,Int.natAbs_natCast] at h
  exact (not_le_of_gt hsmall) (Nat.le_of_dvd (Int.natAbs_pos.mpr (sub_ne_zero.mpr hne))
    (hA.dvd_of_dvd_mul_left h))

#print axioms spacing_num_dvd
#print axioms spacing_num_ne
#print axioms block_schur
#print axioms row_pair_schur
#print axioms actual_phase_spacing_dvd
#print axioms actual_phase_spacing_nonzero

end GoldbachCollab.SeparatedRowBlocks
