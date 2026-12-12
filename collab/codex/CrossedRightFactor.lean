import Mathlib.NumberTheory.ArithmeticFunction.Moebius
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Notes 327–328. Trace, divisibility, scales, interpolation. -/
noncomputable section
open Finset ArithmeticFunction
namespace GoldbachCollab.MajorBridge


variable {i i₁ i₂ i₃ b₁ b₂ u D₀ R C E S d₀ α σ y ρ h r γ : ℝ}

theorem one_column_multiples (hi : i = i₁+i₂+i₃)
    (h₂ : 0 ≤ i₂) (h₁ : i₁ ≤ b₁) (hd : b₁ ≤ D₀) :
    -D₀-2*i₂-i₃ ≤ -i ∧ -b₁-2*i₂-i₃ ≤ -i := by
  constructor <;> linarith

theorem crossed_trace_translation (a b c d j : ℤ) :
    a*(d-c*j) - (b-a*j)*c = a*d-b*c := by
  ring

theorem crossed_trace_conjugate (a b c d p : ℤ) :
    a*d - (b*p)*c = a*d-b*(c*p) := by
  ring

theorem crossed_trace_id {p v h₁ h₂ s t k : ℤ} (hp : p ≠ 0) :
    h₁*(p*t)-h₂*(p*s) = v*(p*k) ↔ h₁*t-h₂*s = v*k := by
  rw [show h₁*(p*t)-h₂*(p*s) = p*(h₁*t-h₂*s) by ring,
      show v*(p*k) = p*(v*k) by ring]
  exact mul_right_inj' hp

theorem crossed_reduced_ratio (hy : 0.148 ≤ y) (hρ : ρ ≤ 0.0625)
    (hS : σ = y+ρ) (hr : r = σ-h) (hu : 0.048 ≤ r)
    (hv : r ≤ 0.085) (hh : 0.136 ≤ h) (_hm : h ≤ 0.167)
    (hmin : 0.055 ≤ ρ) (ha : α ≤ 0.036) (_hl : 0 ≤ d₀)
    (hd : d₀ ≤ ρ-0.0305) :
    h ≤ σ-d₀-0.01 ∧ r-d₀ ≤ y-0.06 ∧
    2*(7/64)*(h+σ) ≤ h ∧
    α+2*d₀-σ+2*(7/64)*h ≤ 0 ∧
    2*(7/64)*σ-(1-2*(7/64))*(ρ+r) ≤ 0 := by
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem crossed_dual_norm {T U D M L J Q : ℝ}
    (hM : M = L+S+R+D) (hq : Q = L+2*S)
    (hu : U = T+i-M) (hh : h = S-R) :
    L+S+i-2*M+(R-i)+T = U-i-D ∧
      J+T-Q = J+D+U-h-i := by
  constructor <;> linarith

theorem crossed_diag_count {g k d F : ℝ}
    (he : F = α+g) (hk : k ≤ g+α-y-d) (hd : 0 ≤ d) :
    2*k+(h+d-ρ) ≤ h-ρ+2*(F-y) := by
  linarith

theorem crossed_harmonic (hu : u ≤ γ) (hi : u ≤ i) :
    -2*(7/64)*i+(1-7/64)*u ≤ (1-3*(7/64))*γ := by
  linarith

def crossedInterpolation (T X G : ℝ) : ℝ :=
  X+G+7/64*max 0 (T-X-3*G)

theorem crossed_interpolate {T X g v d m k : ℝ} (hd : 0 ≤ d)
    (hm : m ≤ g) (hv : m ≤ v) (ht : k ≤ T-2*d-2*v) (hx : k ≤ X+m) :
    k+2*(7/64)*d ≤ crossedInterpolation T X g := by
  unfold crossedInterpolation
  rw [max_def]
  split <;> linarith

theorem crossed_one_min {T X d k : ℝ} (hd : 0 ≤ d)
    (ht : k ≤ T-2*d) (hx : k ≤ X) :
    k+2*(7/64)*d ≤ X+7/64*max 0 (T-X) := by
  rw [max_def]
  split <;> linarith

theorem crossed_switch_length {T M B a A j F U D q W X Y L : ℝ}
    (ht : T ≤ M) (hb : 0 ≤ B) (ha : 0 ≤ a) (hA : 0 ≤ A)
    (hD : 0 ≤ D) (hi : 0 ≤ i)
    (hm : M = A+ρ+S+r+F) (hQ : q = A+ρ+2*S)
    (hj : j ≤ a+S-B) (hx : X = j-D) (hy : Y = T-D)
    (hw : W = S-U) (hh : U ≤ B+i)
    (hl : L = X+Y-q) (hr : r = S-h) (hs : S = ρ+y) :
    L+r-W-i ≤ a+r+F-h ∧ L-y-i ≤ a+r+F-y ∧
    L+S+max X W-W-i-Y ≤ 2*a-ρ ∧
    L+2*a+ρ-X ≤ 2*a+r+F-y := by
  refine ⟨?_,?_,?_,?_⟩
  · linarith
  · linarith
  · rw [max_def]; split <;> linarith
  · linarith

end GoldbachCollab.MajorBridge
end
