import Mathlib.Data.Nat.Totient
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

namespace GoldbachCollab.BalancedSingleRight

/-- One specified progression modulo q with the variable restricted to units modulo A. -/
abbrev Row {A q : ℕ} (h : A.Coprime q) (c : ZMod q) :=
  {z : ZMod (A * q) // ((ZMod.chineseRemainder h z).1).val.Coprime A ∧
    (ZMod.chineseRemainder h z).2 = c}

def rowEquiv {A q : ℕ} (h : A.Coprime q) (c : ZMod q) :
    Row h c ≃ {u : ZMod A // u.val.Coprime A} where
  toFun z := ⟨(ZMod.chineseRemainder h z.val).1, z.property.1⟩
  invFun u := ⟨(ZMod.chineseRemainder h).symm (u.val, c), by
    rw [RingEquiv.apply_symm_apply]
    exact ⟨u.property, rfl⟩⟩
  left_inv z := by
    apply Subtype.ext
    apply (ZMod.chineseRemainder h).injective
    simpa only [RingEquiv.apply_symm_apply] using
      (Prod.ext rfl z.property.2.symm :
        ((ZMod.chineseRemainder h z.val).1, c) = ZMod.chineseRemainder h z.val)
  right_inv u := by
    apply Subtype.ext
    simp

/-- A complete period of length A*q has exactly totient(A) such residues. -/
theorem rowCard {A q : ℕ} [NeZero A] [NeZero q] (h : A.Coprime q) (c : ZMod q) :
    Fintype.card (Row h c) = A.totient := by
  calc
    _ = Fintype.card {u : ZMod A // u.val.Coprime A} := Fintype.card_congr (rowEquiv h c)
    _ = Fintype.card (ZMod A)ˣ := Fintype.card_congr ZMod.unitsEquivCoprime.symm
    _ = _ := ZMod.card_units_eq_totient A

theorem unitTarget {M : Type*} [Monoid M] (w : Mˣ) (t z : M) :
    (w : M) * z = t ↔ z = (↑w⁻¹ : M) * t := by
  constructor
  · intro h
    rw [← h]
    simp
  · intro h
    rw [h]
    simp

/-- Keep this stronger primitive condition before expanding the outer coprimality masks. -/
theorem primitiveAfterDivisor {A q d w : ℕ} (hq : A.Coprime q) (hd : d ∣ A) :
    (w*d).Coprime q ↔ w.Coprime q := by
  rw [Nat.coprime_mul_iff_left]
  exact ⟨And.left, fun hw => ⟨hw, Nat.Coprime.of_dvd_left hd hq⟩⟩

/-- The product of the two dual lengths fits the varying-index spectral large sieve. -/
theorem dualLevelRatio {A r s X Y : ℝ} (hA : A ≠ 0) (hr : r ≠ 0)
    (hs : s ≠ 0) (hY : Y ≠ 0) :
    (r*X/Y)*(r*X*s*Y/A)/(r*s) = r*X^2/A := by
  field_simp

/-- The squared prefactor after the second Poisson transform is exactly A. -/
theorem spectralPrefactor {A W s Y : ℝ} (hA : A ≠ 0) (hW : W ≠ 0)
    (hs : s ≠ 0) (hY : Y ≠ 0) :
    (Y/(W*s*Y/A))^2 * s * (W/Y) * (W*s*Y/A) = A := by
  field_simp

theorem neighbourhood (α γ η t : ℝ) (ha₀ : 99/1000 ≤ α) (ha₁ : α ≤ 101/1000)
    (hg : γ ≤ 301/1000) (he₀ : 59/1000 ≤ η) (he₁ : η ≤ 61/1000)
    (ht₀ : 449/1000 ≤ t) (ht₁ : t ≤ 451/1000) :
    1/2+α+γ+η ≤ 963/1000 ∧ 3/4+(α+γ+η)/2 ≤ 1963/2000 ∧
    7/16 < t ∧ t < 29/64 ∧ 1/2-t < η ∧ (4-7*t-5*α)/8 < η ∧ η < 1/16 := by
  exact ⟨by linarith, by linarith, by linarith, by linarith, by linarith,
    by linarith, by linarith⟩

end GoldbachCollab.BalancedSingleRight

#print axioms GoldbachCollab.BalancedSingleRight.rowEquiv
#print axioms GoldbachCollab.BalancedSingleRight.rowCard
#print axioms GoldbachCollab.BalancedSingleRight.unitTarget
#print axioms GoldbachCollab.BalancedSingleRight.primitiveAfterDivisor
#print axioms GoldbachCollab.BalancedSingleRight.dualLevelRatio
#print axioms GoldbachCollab.BalancedSingleRight.spectralPrefactor
#print axioms GoldbachCollab.BalancedSingleRight.neighbourhood
