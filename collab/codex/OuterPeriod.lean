import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Int.ModEq
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge

/-! Finite and real-variable parts of notes 345–347. -/

section
variable {D D₀ b₁ b₂ k k₂ a X Y I T Z : ℝ}

-- All real variables in this lemma are logarithms of the scales.
theorem outer_old_weights (hd : D ≤ D₀) (hb₁ : b₁ ≤ D) (hb₂ : b₂ ≤ D)
    (hk : 0 ≤ k) (hk₂ : 0 ≤ k₂) (he : b₁+b₂ = D+k+2*k₂)
    (hi : I=X-b₁-a) (ht : T=Y-b₂-a)
    (hz : Z=D+7*k/32-D₀-b₁-b₂) :
    Z ≤ -D₀ ∧ Z+b₂ ≤ 0 ∧ Z+b₂+T-I ≤ Y-X ∧
    D+7*k/32-b₁-b₂ ≤ 0 := by
  repeat' apply And.intro
  all_goals linarith

theorem outer_pole_weight {g d P : ℝ}
    (hc : D₀=P-2*d) (hd : d ≤ g) (hz : Z ≤ -D₀) :
    Z+X-3*a+d-2*g ≤ X-P-3*a+d := by linarith

theorem outer_switched_length {q u l g : ℝ} (hl : l=X+Y-q) :
    l+2*g+Y-X-u=2*(g+Y)-q-u ∧ l-Y=X-q := by
  constructor <;> linarith

theorem outer_selberg_index (d₀ dA z₁ z₂ h i m : ℤ) :
    (d₀*dA*z₁*h*i)*(d₀*z₂*m)*(dA*z₁*z₂)
      = (d₀*dA*(z₁*z₂))^2*(h*i*m) := by ring

theorem outer_sparse_small {H S K d B : ℝ} (hH : 0 ≤ H) (hS : 0 < S)
    (hd : 1 ≤ d) (hdK : d*S ≤ K) (hB : 0 ≤ B)
    (hb : B*(d*S) ≤ H*(d*S+K)) :
    d*B^2*S^2 ≤ 4*H^2*K^2 := by
  have hd' : 0 < d := by linarith
  have hl : 0 ≤ B*(d*S) := by positivity
  have h1 : B*(d*S) ≤ 2*H*K := by
    nlinarith [mul_le_mul_of_nonneg_left hdK hH]
  have h2 := pow_le_pow_left₀ hl h1 2
  have h3 := mul_le_mul_of_nonneg_right (show d ≤ d^2 by nlinarith) (sq_nonneg (B*S))
  nlinarith only [h2, h3]

theorem outer_sparse_large {H K d B : ℝ}
    (hd : 0 ≤ d) (hB : 0 ≤ B) (h1 : B ≤ H) (h2 : d*B ≤ K) :
    d*B^2 ≤ H*K := by
  have h3 := mul_le_mul h2 h1 hB (show 0 ≤ K from le_trans (by positivity) h2)
  nlinarith only [h3]

-- Subdivision after the coprimality condition in (5) of note 346.
theorem outer_scaled_norm {d z h p m B T : ℝ}
    (hd : 0 < d) (hz : 0 < z) (hh : 0 ≤ h)
    (h1 : p ≤ h*m) (h2 : d*z*m*B^2 ≤ T) :
    d*z*p*B^2 ≤ h*T := by
  have h3 := mul_le_mul_of_nonneg_left h1 (show 0 ≤ d*z*B^2 by positivity)
  have h4 := mul_le_mul_of_nonneg_left h2 hh
  nlinarith only [h3,h4]

theorem outer_length_after_descent {j n κ g Q R d : ℝ}
    (hd : 0 ≤ d) (hk : κ ≤ d) (hi : X ≤ j-d) (ht : Y ≤ n-d) :
    X+Y-(Q-κ) ≤ j+n-Q ∧ 2*g+2*Y-(Q-κ)-R ≤ 2*g+2*n-Q-R ∧
      X-(Q-κ) ≤ j-Q := by
  repeat' apply And.intro
  all_goals linarith

end

theorem outer_residue_class {c d v s g i : ℤ}
    (hd : d*s ≡ c [ZMOD g]) (hi : s*v*i ≡ 1 [ZMOD g]) :
    d ≡ c*v*i [ZMOD g] := by
  calc
    d = d*1 := by ring
    _ ≡ d*(s*v*i) [ZMOD g] := hi.symm.mul_left d
    _ = d*s*v*i := by ring
    _ ≡ c*v*i [ZMOD g] := (hd.mul_right v).mul_right i

theorem outer_unit_phase {c d g z i r : ℤ} (hd : d=c*i+g*z)
    (hr : d*r ≡ 1 [ZMOD c]) : z*(g*r) ≡ 1 [ZMOD c] := by
  have he : g*z ≡ d [ZMOD c] := by
    rw [Int.modEq_iff_dvd]
    exact ⟨i, by rw [hd]; ring⟩
  rw [show z*(g*r)=g*z*r by ring]
  exact (he.mul_right r).trans hr

theorem outer_completion_phase {c d g z i : ℤ} (hd : d=c*i+g*z) (j : ℤ) :
    j*d=c*(j*i)+g*(j*z) := by rw [hd]; ring

theorem outer_cancel_common (c v b g h a : ℤ) :
    (a*(b*g)*h)*(c*v)=(a*g*h)*(c*(b*v)) := by ring

theorem outer_phase_difference (a h h' s t u z : ℤ) :
    a*h*(z*t*u)-a*h'*(z*s*u)=a*(h*t-h'*s)*(z*u) := by ring

section
variable {q s n r f g h E : ℝ}

theorem outer_relative_exponent (hf : f=n+r-q) (hh : h=2*q+f-1)
    (he : E=q+f/2+3*s/2+2*r-1) :
    r+h+(f+s)/2-(n-s)=E ∧ f+h-s=2*(n+r)-1-s ∧ 2*h-(n+r)=3*q+f-2 := by
  repeat' apply And.intro
  all_goals linarith

theorem outer_less_than_peak (hg : g ≤ f) :
    g/2+7/64*(f-g) ≤ f/2 ∧ g+h-2*r ≤ f+h-2*r ∧
    2*(g+h)-3*r ≤ 2*(f+h)-3*r ∧ g+2*h-s-r ≤ f+2*h-s-r := by
  repeat' apply And.intro
  all_goals linarith

theorem outer_spectral_cost {j k Q : ℝ}
    (hj : j=f+s+r) (hk : k=h+s) (hq : Q=2*s+2*r) :
    j+k-Q-r=f+h-2*r ∧ 2*f+2*k-Q-r=2*(f+h)-3*r ∧
      j+2*h-Q=f+2*h-s-r ∧ j+s-Q=f-r := by
  repeat' apply And.intro
  all_goals linarith

theorem outer_cutoff {j j₀ k k₀ : ℝ} (hj : j ≤ j₀)
    (hk : k ≤ k₀) (h0 : 0 ≤ k) (hr : 7/32*k₀ ≤ h) :
    j/2+7/64*(j₀-j) ≤ j₀/2 ∧
      max (-h) (k-k₀)/2+7/64*(k₀-k) ≤ 0 := by
  constructor
  · linarith
  · rcases le_total (-h) (k-k₀) with h₁|h₁
    · rw [max_eq_right h₁]
      linarith
    · rw [max_eq_left h₁]
      linarith

end
end GoldbachCollab.MajorBridge
end
