import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Int.ModEq
import Mathlib.RingTheory.Coprime.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge

/-! Note 315. Local identities, residue collisions and exponent margins. -/

theorem paired_inverse_collision {s x d u r t n m : ℤ}
    (hn : n*r = x*d + s*u) (hm : m*t ≡ x*d [ZMOD s]) :
    n*r ≡ m*t [ZMOD s] := by
  apply Int.ModEq.trans _ hm.symm
  rw [Int.modEq_iff_dvd, hn]
  exact ⟨-u, by ring⟩

theorem paired_zero_residue {s x d r : ℤ} (hx : IsCoprime s x)
    (h : x*d=s*r) : s ∣ d := by
  obtain ⟨i,j,hij⟩ := hx
  refine ⟨i*d+j*r, ?_⟩
  linear_combination j*h - d*hij

theorem paired_cusp_unit {a p w x b d : ℤ} (h : x*d*w-b*p=1)
    (ha : a ∣ w) (t : ℤ) : w*t-p*b ≡ 1 [ZMOD a] := by
  obtain ⟨k,hk⟩ := ha
  rw [Int.modEq_iff_dvd]
  exact ⟨k*(x*d-t), by linear_combination (x*d-t)*hk - h⟩

theorem paired_direct_scale {S X Y b₁ b₂ U V C D Ω I T : ℝ}
    (hx : I*b₁*U=X) (hy : T*b₂*U=Y) (h : X*Y*Ω = S*C*D*V^2) :
    I*T*(b₁*b₂)*U^2*Ω = S*C*D*V^2 := by
  rw [← h, ← hx, ← hy]
  ring

theorem paired_dual_scale {s₁ κ g S C D D' X Y V Ω : ℝ}
    (hs : s₁*g=S) (hd : D'*κ=D)
    (hxy : X*Y*Ω=S*C*D*V^2)
    (b₁ b₂ U : ℝ) :
    (C*V^2*b₁*U)*(s₁*κ*C*V^2*b₂*U)*g*D' =
      X*Y*Ω*C*V^2*(b₁*b₂)*U^2 := by
  rw [hxy]
  linear_combination C^2*V^4*b₁*b₂*U^2*D'*κ * hs +
    S*C^2*V^4*b₁*b₂*U^2 * hd

theorem paired_low_scale {B U X Y N I T : ℝ}
    (h : X*Y=N) (h' : B*U^2*I*T=X*Y) :
    (U*I*T)^2 * (B*U)^2 = N^2 := by
  rw [← h, ← h']
  ring

theorem paired_low_cancel {s u d : ℕ} (h : s ∣ d*u) :
    s ∣ d * Nat.gcd s u := by
  rw [← Nat.gcd_mul_left]
  exact Nat.dvd_gcd (dvd_mul_left _ _) h

theorem paired_low_margin {r p : ℝ} (h₁ : 0.36 ≤ r)
    (h₂ : r ≤ 0.502) (h₃ : 0.47 ≤ p) :
    -r ≤ -0.36 ∧ r-2*p ≤ -0.438 ∧ r-1 ≤ -0.498 := by
  constructor
  · linarith
  constructor <;> linarith

theorem paired_new_small {p u : ℝ} (hp : 0.47 ≤ p) (hu : u ≤ 1/4) :
    0.002+2*u-p ≤ 0.032 ∧ 0.002+2*(7/64:ℝ) ≤ 0.26 := by
  constructor <;> linarith

theorem paired_new_large {p u r : ℝ} (hp : 0.47 ≤ p)
    (hu : 1/4 ≤ u) (hr : 0.36 ≤ r) :
    0.002+1-p-2*u ≤ 0.032 ∧ 0.002+1-p-u-r ≤ 0.26 ∧
    0.002+1-p-r ≤ 0.26 := by
  constructor
  · linarith
  constructor <;> linarith

end GoldbachCollab.MajorBridge
end
