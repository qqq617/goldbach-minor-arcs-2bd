import CleanFourierMask

open Finset
open scoped ComplexConjugate
namespace GoldbachCollab.RowPhaseBound
open GoldbachCollab.CleanFourierMask

variable {u r : ℕ} [NeZero u] [NeZero r]

noncomputable def rowMass {I : Type*} (P : Finset I) (row : I → ZMod u)
    (w : I → ℂ) (z : ZMod u) :=
  ∑ p ∈ P with row p = z, w p

noncomputable def rowPhase {I : Type*} (P : Finset I) (row : I → ZMod u)
    (w : I → ℂ) (A j : ZMod u) :=
  ∑ p ∈ P, w p * ZMod.stdAddChar (j*(A*row p))

/-- Exact one-coordinate Parseval after the row labels have been grouped.
The samples may have repeated rows. -/
theorem row_parseval {I : Type*} (P : Finset I) (row : I → ZMod u)
    (w : I → ℂ) (A : ZMod u) (hA : IsUnit A) :
    (∑ j, ‖rowPhase P row w A j‖^2) =
      (u:ℝ) * ∑ z, ‖rowMass P row w z‖^2 := by
  have H (j : ZMod u) : rowPhase P row w A j = eval A (rowMass P row w) j := by
    unfold rowPhase eval rowMass
    symm
    calc
      _ = ∑ z, ∑ p ∈ P with row p = z, w p * ZMod.stdAddChar (j*(A*row p)) := by
        apply sum_congr rfl
        intro z _
        rw [sum_mul]
        apply sum_congr rfl
        intro p hp
        rw [(mem_filter.mp hp).2]
      _ = _ := sum_fiberwise_of_maps_to (fun _ _ => mem_univ _) _
  simp only [H, parseval A hA]

private theorem fibre_mass_bound {I : Type*} (P : Finset I) (w : I → ℂ) :
    ‖∑ p ∈ P, w p‖^2 ≤ (P.card:ℝ) * ∑ p ∈ P, ‖w p‖^2 := by
  apply (pow_le_pow_left₀ (norm_nonneg _) (norm_sum_le P w) 2).trans
  simpa using sum_mul_sq_le_sq_mul_sq P (fun _ => (1:ℝ)) (fun p => ‖w p‖)

/-- Fibres of size at most M give a sharp one-coordinate bound. The
coefficients can depend arbitrarily on the other (fixed) coordinate. -/
theorem row_bound {I : Type*} (P : Finset I) (row : I → ZMod u)
    (w : I → ℂ) (A : ZMod u) (hA : IsUnit A) (M : ℕ)
    (hM : ∀ z, (P.filter fun p => row p=z).card ≤ M) :
    (∑ j, ‖rowPhase P row w A j‖^2) ≤ (u:ℝ)*(M:ℝ)*∑ p ∈ P, ‖w p‖^2 := by
  rw [row_parseval P row w A hA, mul_assoc]
  apply mul_le_mul_of_nonneg_left _ (Nat.cast_nonneg _)
  calc
    _ ≤ ∑ z : ZMod u, (M:ℝ) * ∑ p ∈ P with row p=z, ‖w p‖^2 := by
      apply sum_le_sum
      intro z _
      unfold rowMass
      exact (fibre_mass_bound _ w).trans (mul_le_mul_of_nonneg_right
        (by exact_mod_cast hM z) (sum_nonneg fun _ _ => sq_nonneg _))
    _ = _ := by
      rw [← mul_sum, sum_fiberwise_of_maps_to (fun _ _ => mem_univ _)]

private theorem residue_char (v : ℤ) (h : NeZero (u*r)) :
    ZMod.stdAddChar (((r:ℤ)*v : ℤ) : ZMod (u*r)) =
      ZMod.stdAddChar (v : ZMod u) := by
  rw [ZMod.stdAddChar_coe, ZMod.stdAddChar_coe]
  congr 1
  push_cast
  have nu : (u:ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne u)
  have nr : (r:ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne r)
  field_simp

private theorem char_norm {c : ℕ} [NeZero c] (t : ZMod c) : ‖ZMod.stdAddChar t‖ = 1 := by
  rw [ZMod.stdAddChar_apply, Circle.norm_coe]

/-- An integer representative eta0 of the r-frequency leaves a complete
u-average on eta0+rj. The coefficient w is allowed to depend on eta0,
but is held fixed in j. No assumption on injectivity of either coordinate. -/
theorem fixed_residue_bound {I : Type*} [NeZero (u*r)] (P : Finset I) (x : I → ℤ)
    (w : I → ℂ) (eta₀ A : ℤ) (huA : IsUnit (A:ZMod u)) (M : ℕ)
    (hM : ∀ z : ZMod u, (P.filter fun p => (x p : ZMod u)=z).card ≤ M) :
    (∑ j : ZMod u, ‖∑ p ∈ P, w p * ZMod.stdAddChar
      (((A*(eta₀+r*(j.val:ℤ))*x p : ℤ)) : ZMod (u*r))‖^2) ≤
       (u:ℝ)*(M:ℝ)*∑ p ∈ P, ‖w p‖^2 := by
  let g := fun p => w p * ZMod.stdAddChar (((A*eta₀*x p : ℤ)) : ZMod (u*r))
  have h := row_bound P (fun p => (x p : ZMod u)) g (A:ZMod u) huA M hM
  have he (j : ZMod u) : (∑ p ∈ P, w p * ZMod.stdAddChar
      (((A*(eta₀+r*(j.val:ℤ))*x p : ℤ)) : ZMod (u*r))) =
      rowPhase P (fun p => (x p : ZMod u)) g (A:ZMod u) j := by
    unfold rowPhase g
    apply sum_congr rfl
    intro p _
    have hArg : A*(eta₀+r*(j.val:ℤ))*x p = A*eta₀*x p + (r:ℤ)*(A*j.val*x p) := by ring
    rw [hArg, Int.cast_add, AddChar.map_add_eq_mul, residue_char]
    simp only [Int.cast_mul, Int.cast_natCast, ZMod.natCast_zmod_val]
    ring_nf
  simpa only [he, g, Complex.norm_mul, char_norm, mul_one] using h


noncomputable def liftedRow {I : Type*} [NeZero (u*r)] (P : Finset I) (x : I → ℤ)
    (w : ℤ → I → ℂ) (A eta₀ : ℤ) (j : ZMod u) :=
  ∑ p ∈ P, w eta₀ p * ZMod.stdAddChar ((A*(eta₀+r*(j.val:ℤ))*x p : ℤ) : ZMod (u*r))

/-- Dual pairing on any set J of r-frequency representatives. Pair weights
may depend on the representative but not on the remaining u-frequency.
This version directly takes the absolute sums across the representatives
and u-frequencies, so it also allows independent phases on the left table. -/
theorem dual_residue_pairing {I : Type*} [NeZero (u*r)]
    (P : Finset I) (x : I → ℤ) (w : ℤ → I → ℂ) (A : ℤ) (huA : IsUnit (A:ZMod u))
    (J : Finset ℤ) (U : ℤ → ZMod u → ℂ) (M : ℕ)
    (hM : ∀ z : ZMod u, (P.filter fun p => (x p : ZMod u)=z).card ≤ M) :
    (∑ eta ∈ J, ∑ j, ‖U eta j * liftedRow (r := r) P x w A eta j‖)^2 ≤
      (∑ eta ∈ J, ∑ j, ‖U eta j‖^2) *
      (((u:ℝ)*M) * ∑ eta ∈ J, ∑ p ∈ P, ‖w eta p‖^2) := by
  let Q := J ×ˢ (univ : Finset (ZMod u))
  have h := sum_mul_sq_le_sq_mul_sq Q (fun z => ‖U z.1 z.2‖)
    (fun z => ‖liftedRow (r := r) P x w A z.1 z.2‖)
  simp only [Q, sum_product, ← Complex.norm_mul] at h
  apply h.trans
  apply mul_le_mul_of_nonneg_left _ (sum_nonneg fun _ _ => sum_nonneg fun _ _ => sq_nonneg _)
  rw [mul_sum]
  apply sum_le_sum
  intro eta _
  exact fixed_residue_bound (r := r) P x (w eta) eta A huA M hM

#print axioms row_parseval
#print axioms row_bound
#print axioms fixed_residue_bound
#print axioms dual_residue_pairing
end GoldbachCollab.RowPhaseBound
