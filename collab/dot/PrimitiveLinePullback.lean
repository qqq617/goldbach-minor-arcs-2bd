import Mathlib.Data.ZMod.Basic
import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.Algebra.BigOperators.Group.Finset.Defs
import Mathlib.Logic.Equiv.Option
import Mathlib.Tactic.Ring

open scoped BigOperators

namespace GoldbachCollab.PrimitiveLinePullback

/-- Dividing out the first prime is an exact primitive-coordinate change
on its finite slope, under the first unit condition. -/
theorem isCoprime_line_iff {d v p c : ℤ} (h : IsCoprime d p) :
    IsCoprime d (v * d + p * c) ↔ IsCoprime d c := by
  constructor
  · intro h'
    exact (IsCoprime.of_mul_add_right_right h').of_mul_right_right
  · intro hc
    obtain ⟨x, y, hxy⟩ := h.mul_right hc
    refine ⟨x - y * v, y, ?_⟩
    calc
      (x - y * v) * d + y * (v * d + p * c) = x * d + y * (p * c) := by ring
      _ = 1 := hxy

theorem line_congruence {d v p a : ℤ} (hp : p ≠ 0) :
    p ∣ a - v * d ↔ ∃! c : ℤ, a = v * d + p * c := by
  constructor
  · rintro ⟨c, hc⟩
    have h : a = v * d + p * c := by
      calc
        a = v * d + (a - v * d) := by ring
        _ = _ := by rw [hc]
    refine ⟨c, h, ?_⟩
    intro b hb
    exact mul_left_cancel₀ hp (add_left_cancel (hb.symm.trans h))
  · rintro ⟨c, hc, -⟩
    refine ⟨c, ?_⟩
    rw [hc]
    ring

variable {F : Type*} [Field F]

/-- The unit-shear chart on finite slopes. -/
def slopeEquiv (v p : F) (hp : p ≠ 0) : F ≃ F where
  toFun x := v + p * x
  invFun y := p⁻¹ * (y - v)
  left_inv x := by simp [hp]
  right_inv y := by simp [hp]

/-- The missing value in Option is the infinity coordinate. -/
def projectiveEquiv (v p : F) (hp : p ≠ 0) : Option F ≃ Option F :=
  Equiv.optionCongr (slopeEquiv v p hp)

@[simp]
theorem projectiveEquiv_none (v p : F) (hp : p ≠ 0) :
    projectiveEquiv v p hp none = none := rfl

@[simp]
theorem projectiveEquiv_some (v p x : F) (hp : p ≠ 0) :
    projectiveEquiv v p hp (some x) = some (v + p * x) := rfl

/-- Coordinates recorded by the finite slope chart agree with the linear
vector map taking (d,c) to (d,v*d+p*c). -/
theorem finite_slope_pullback (v p d c : F) (hd : d ≠ 0) :
    (v * d + p * c) / d = v + p * (c / d) := by
  rw [add_div, mul_div_assoc, mul_div_assoc, div_self hd, mul_one]

/-- The mean and, with a different integrand, the squared energy are
preserved on the full finite line, including infinity. -/
theorem projective_sum_comp {A : Type*} [AddCommMonoid A] [Fintype F]
    (v p : F) (hp : p ≠ 0) (w : Option F → A) :
    (∑ x : Option F, w (projectiveEquiv v p hp x)) = ∑ x : Option F, w x := by
  exact (projectiveEquiv v p hp).sum_comp w

#print axioms isCoprime_line_iff
#print axioms line_congruence
#print axioms projectiveEquiv_none
#print axioms projectiveEquiv_some
#print axioms finite_slope_pullback
#print axioms projective_sum_comp

end GoldbachCollab.PrimitiveLinePullback
