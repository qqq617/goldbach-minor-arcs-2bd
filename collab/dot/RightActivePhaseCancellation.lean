import Mathlib.Algebra.Field.ZMod
import Mathlib.Analysis.SpecialFunctions.Complex.CircleAddChar
import Mathlib.Data.Int.GCD
import Mathlib.RingTheory.Coprime.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

open Finset
namespace GoldbachCollab.RightActivePhaseCancellation

section Prime
variable {p : ℕ} [Fact p.Prime]

noncomputable def meanUnit (w : ZMod p → ℂ) : ℂ :=
  (∑ t, if t = 0 then 0 else w t) / ((p : ℂ) - 1)

noncomputable def unitCentered (w : ZMod p → ℂ) (t : ZMod p) : ℂ :=
  if t = 0 then 0 else w t - meanUnit w

noncomputable def fourier (w : ZMod p → ℂ) (v : ZMod p) : ℂ :=
  (∑ t, w t * ZMod.stdAddChar (-v * t)) / (p : ℂ)

private theorem sum_units_erase (w : ZMod p → ℂ) :
    (∑ t, if t = 0 then (0 : ℂ) else w t) = (∑ t, w t) - w 0 := by
  classical
  have hs := sum_erase_add (univ : Finset (ZMod p)) w (a := 0) (mem_univ 0)
  have hh := sub_eq_iff_eq_add.mpr hs.symm
  have he : (univ : Finset (ZMod p)).erase 0 = univ.filter (fun x => x≠0) := by ext; simp
  rw [he,sum_filter] at hh
  simpa only [ite_not] using hh.symm

private theorem p_ne_one : (p : ℂ) - 1 ≠ 0 := by
  apply sub_ne_zero.mpr
  exact_mod_cast (Fact.out : p.Prime).ne_one

private theorem isolated_unit_char (v : ZMod p) :
    (∑ t, if t = 0 then (0 : ℂ) else ZMod.stdAddChar (-v * t)) =
      (if v = 0 then (p : ℂ) else 0) - 1 := by
  rw [sum_units_erase, mul_zero, AddChar.map_zero_eq_one]
  simp_rw [mul_comm (-v)]
  rw [AddChar.sum_mulShift _ (ZMod.isPrimitive_stdAddChar p), ZMod.card]
  simp [neg_eq_zero]

/-- Exact normalized additive transform of a right bump with its
multiplicative unit mean removed. The subtraction includes the old zero
residue, which must remain zero in the physical table. -/
theorem centered_fourier_formula (w : ZMod p → ℂ) (hw : w 0 = 0) (v : ZMod p) :
    fourier (unitCentered w) v = fourier w v -
      meanUnit w / (p : ℂ) * ((if v = 0 then (p : ℂ) else 0) - 1) := by
  classical
  have ht (t : ZMod p) :
      unitCentered w t * ZMod.stdAddChar (-v*t) =
        w t * ZMod.stdAddChar (-v*t) -
          meanUnit w * (if t=0 then 0 else ZMod.stdAddChar (-v*t)) := by
    by_cases h : t=0 <;> simp [unitCentered,h,hw,sub_mul]
  unfold fourier
  simp_rw [ht,sum_sub_distrib,← mul_sum,isolated_unit_char]
  ring

theorem centered_fourier_zero (w : ZMod p → ℂ) (hw : w 0 = 0) :
    fourier (unitCentered w) 0 = 0 := by
  rw [centered_fourier_formula w hw]
  have hp : (p : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (Fact.out : p.Prime).ne_zero
  simp only [meanUnit, sum_units_erase, hw, sub_zero, fourier, neg_zero,
    zero_mul, AddChar.map_zero_eq_one, mul_one, ite_true]
  field_simp [hp, p_ne_one (p := p)]
  ring

end Prime

/-- The active local frequency after setting Z=yB. All inverses are in
one right prime field; there is no u/r coprimality assumption. -/
theorem local_frequency {F : Type*} [Field F] (d U a B u r y z : F)
    (hD : d = U * a * B) (hy : y = u * z)
    (hu : u ≠ 0) (hr : r ≠ 0) (hU : U ≠ 0) (ha : a ≠ 0) (hB : B ≠ 0) :
    (y * B / (u * r)) * (r * a / d) = z / U := by
  subst d
  subst y
  field_simp [hu, hr, hU, ha, hB]

/-- The short-ℓ CRT lock comes from the same frequency y as the right lock. -/
theorem left_lock_from_frequency {R : Type*} [CommRing R]
    (ell B y A alpha U a d : R)
    (hD : d = U * a * B) (hy : y = U * alpha)
    (h : ell * d * alpha = - A * a) (ha : IsUnit a) :
    ell * B * y = -A := by
  have he : a * (ell * B * y) = a * (-A) := by
    calc
      _ = ell * d * alpha := by rw [hD,hy]; ring
      _ = _ := by rw [h]; ring
  exact ha.mul_left_cancel he

/-- After recovering a local short frequency, the integer whose right prime
divisor is counted cannot vanish. -/
theorem right_lock_nonzero (u r v y B : ℤ) (hc : IsCoprime u B) (hy : ¬u ∣ y) :
    u * r * v - y * B ≠ 0 := by
  intro hz
  have hdiv : u ∣ y * B := by
    refine ⟨r * v, ?_⟩
    linear_combination -hz
  exact hy (hc.dvd_of_dvd_mul_right hdiv)

/-- The only way the integer used in the left divisor switch can vanish
when all right primes dividing B avoid A is that B is a unit. -/
theorem left_lock_zero_requires_unit (ell B y A : ℤ) (hc : IsCoprime B A)
    (hz : ell * B * y + A = 0) : IsUnit B := by
  have hdiv : B ∣ A := by
    refine ⟨-(ell * y), ?_⟩
    linear_combination hz
  exact hc.isUnit_of_dvd hdiv

#print axioms centered_fourier_formula
#print axioms centered_fourier_zero
#print axioms local_frequency
#print axioms left_lock_from_frequency
#print axioms right_lock_nonzero
#print axioms left_lock_zero_requires_unit
end GoldbachCollab.RightActivePhaseCancellation
