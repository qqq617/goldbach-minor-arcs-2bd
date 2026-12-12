import Mathlib.NumberTheory.ArithmeticFunction.Moebius
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Note 327. Local factors and scales of the one-column transformation. -/
noncomputable section
open Finset ArithmeticFunction
namespace GoldbachCollab.MajorBridge


theorem one_column_conductor (c d j : ℕ) (h : 2 ≤ c) (hd : d ≤ c)
    (h₂ : 2 ≤ d → j = 0) (h₁ : d = 1 → j ≤ 1) (h₀ : d = 0 → j ≤ 2) :
    j + d ≤ c := by
  by_cases ha : 2 ≤ d
  · rw [h₂ ha, zero_add]; exact hd
  by_cases hb : d = 0
  · have he := h₀ hb
    lia
  have he := h₁ (by lia)
  lia

theorem one_column_bad_prime (cs qs ls vs ps : ℕ)
    (h : 2 ≤ cs) (hc : cs ≤ 1 + qs + ls) (hq : qs = 0)
    (hp : ps + vs = 1) (hl : 1 ≤ ps → ls = 0) : 1 ≤ ls ∧ vs = 1 := by
  by_cases hs : 1 ≤ ps
  · have := hl hs
    lia
  lia

theorem one_column_old_divisor {D C b κ : ℕ} (hb : b ∣ D)
    (hk : κ ∣ D) (hu : Nat.Coprime κ b) :
    κ*b ∣ D ∧ κ*b*C ∣ D*C := by
  have ht := hu.mul_dvd_of_dvd_of_dvd hk hb
  refine ⟨ht, ?_⟩
  obtain ⟨r, hD⟩ := ht
  exact ⟨r, by rw [hD]; ring⟩

variable {X Y R S P C V W Z D₀ D b₁ b₂ k κ U B T I E : ℝ}

theorem one_column_norm (hi : I = X-b₁-U) (ht : T = Y-b₂-U)
    (hb : B = b₁+b₂) :
    2*U+I+T+R-(X+Y+R)+D-D₀+2*(7/64)*k =
      D+2*(7/64)*k-D₀-B := by
  linarith

theorem one_column_loss (h₁ : D+k ≤ B) (h₂ : 0 ≤ k)
    (h₃ : E = D+2*(7/64)*k-D₀-B) : E ≤ -D₀ := by
  linarith

theorem one_column_first_part {e b lam : ℝ} (he : 0 ≤ e) (hb : 0 ≤ b)
    (hl : lam ≤ 0) (h : E ≤ 0) :
    E+(2*(7/64)-1)*(e+b)+(1-2*(7/64))*lam+R ≤ R := by
  linarith

theorem one_column_length_part {s e C' T' : ℝ} (hi : I = X-b₁-U)
    (ht : T = Y-b₂-U) (h : E ≤ -D₀) (ha : 0 ≤ b₁)
    (hk : κ+b₂ ≤ D₀) (hs : s ≤ S) (he : C'+e ≤ C)
    (hL : T' ≤ s+κ+C'+2*V+e-T) :
    E+I-C-2*V+T' ≤ S+X-Y := by
  linarith

theorem one_column_orth_part {s : ℝ} (hi : I = X-b₁-U)
    (h : E ≤ -D₀) (ha : 0 ≤ b₁) (hu : 0 ≤ U)
    (hs : s ≤ S) (hc : C+D₀ = P) (hz : X+Y-P = W+Z) :
    E+I-C-2*V+s ≤ S+W-Y-(2*V-Z) := by
  linarith

theorem one_column_continuous {M b a : ℝ} (ht : T = Y-b₂-U)
    (hm : M ≤ b₂+U) (hd : D₀+2*b = P) (hz : X+Y-P = W+Z) :
    -D₀-2*V-b+2*a+b+T+M ≤ 2*b+2*a+W-X-(2*V-Z) := by
  linarith

theorem one_column_count {b v L : ℝ} (h : b ≤ v) :
    L-Z-b+(2*b+W-X-(2*V-Z))+2*V ≤ L+v+W-X := by
  linarith

end GoldbachCollab.MajorBridge
end
