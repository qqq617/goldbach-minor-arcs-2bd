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

/-! Positive extension, common factors and the exponents in notes 387–389. -/

set_option maxHeartbeats 1200000

theorem quotient_transfer_extension {α : Type*} (I : Finset α)
    (w R : α → ℝ) (P : α → Prop) [DecidablePred P]
    (h : ∀ i ∈ I, 0 ≤ w i) :
    ∑ i ∈ I.filter P, w i * R i ^ 2 ≤ ∑ i ∈ I, w i * R i ^ 2 := by
  apply Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset P I)
  intro i hi _
  exact mul_nonneg (h i hi) (sq_nonneg _)

theorem quotient_transfer_units (u d a b i c y z w : ℤ)
    (hd : d = u*a + c*y) (hb : d*b = 1 + c*z) (hi : a*i = 1 + c*w) :
    u*b-i = c*(z*i-y*b*i-w*u*b) := by
  linear_combination -b*i*hd + i*hb - (u*b)*hi

theorem quotient_transfer_shared (x y h h' m s t c u v : ℤ)
    (ha : x*(m*s) = 1+c*u) (hb : y*(m*t) = 1+c*v) :
    m*s*t*(h*x-h'*y) - (h*t-h'*s) = c*(h*t*u-h'*s*v) := by
  linear_combination h*t*ha - h'*s*hb

theorem quotient_transfer_scaling (a b d k r i j : ℤ) (hab : a*b = d*k) :
    (a*(r*i))*(b*(r*j)) = d*(k*r^2*(i*j)) := by
  linear_combination r^2*i*j*hab

variable {s h q b f r m v d l : ℝ}

theorem quotient_transfer_cost (hf : f=b+s-q) (hh : h=b+s+q-1) (g : ℝ) :
    f+h-s=2*b+s-1 ∧ f+2*h-b-s=2*b+q+2*s-2 ∧
    1+(h+s-m)+(s-g)+(f-g)-(2*s-m)-2*(b+s-g)=0 ∧
    b+s-m/2+(2*s-m)+(s-g+f-g)/2+h-(2*b+3*s) =
       h+(s+f)/2-b-g-3*m/2 ∧ 2*(h+(s+f)/2-b)=b+q+4*s-2 := by
  repeat' apply And.intro
  all_goals linarith

theorem quotient_transfer_large (hh : s ≤ 2*h) (hh0 : 0 ≤ h) (hm : 0 ≤ m)
    (hv : h ≤ 2*v) (hl : l ≤ h+s-m-v-d) :
    4*(7/64)*l+2*min (d-h) m-d ≤ m ∧
    2*h-m-2*v+2*max (-h) (-v) ≤ -m ∧
    2*(7/64)*(h+s) ≤ h := by
  have h₁ := min_le_left (d-h) m
  have h₂ := min_le_right (d-h) m
  refine ⟨by linarith,?_,by linarith⟩
  rcases max_choice (-h) (-v) with h'|h' <;> rw [h'] <;> linarith

theorem quotient_transfer_phase (hr : r=s-h) :
    let T := l+s+r+v-m-d
    let P := s-m-d
    let R := r-m-d
    let V := m+d+v
    T=l+P+R+V ∧
      (s-m-d)+(2*s-m)-(s-m+h-v)=s+r+v-m-d ∧
      s+d-2*(s+r+v-m)+T+R=l-v-d ∧
      (T-(s-m/2))/2-(d+v)/2=l/2+r/2-m/4-d ∧
      d+2*P-(2*s-m)= -m-d := by
  dsimp only
  repeat' apply And.intro
  all_goals linarith

theorem quotient_transfer_inverse (hr : r=s-h) (hv : 2*v ≤ h) (hh : s ≤ 2*h)
    (hm : 0 ≤ m) (hd : 0 ≤ d) :
    r/2-m/4-d ≤ 3*m/4 ∨
    (m+d ≤ r/2 ∧ v+r ≤ s-m-d ∧
       (7*(r-m-d) ≤ s-m-d →
        let P := s-m-d
        let R := r-m-d
        let V := m+d+v
        V+3*R ≤ P ∧ V+2*R ≤ P ∧ P/2+2*(V+R) ≤ P+2*V)) := by
  by_cases hc : m+d ≤ r/2
  · right
    refine ⟨hc, by linarith, ?_⟩
    intro h'
    dsimp only
    exact ⟨by linarith, by linarith, by linarith⟩
  · left
    linarith

theorem quotient_transfer_recovery (hm : 0 ≤ m) (hd : 0 ≤ d) (hl : l ≤ 0)
    (hv : 0 ≤ v) :
    (1/2-7/64)*l-(d+v)/2-(l+m+d+v)/4 ≤ 0 ∧
    (1/2-7/64)*l-(d+v)/2+(m+d+v)/2+
      max 0 (r-m-d-6*(s-m-d)/17)/2 ≤ m/2+max 0 (r-6*s/17)/2 ∧
    -3*m/2 + m/2 + m/12 + 3*m/4 = -m/6 := by
  have h₁ := le_max_left (0:ℝ) (r-6*s/17)
  have h₂ := le_max_right (0:ℝ) (r-6*s/17)
  refine ⟨by linarith,?_,by linarith⟩
  rcases max_choice (0:ℝ) (r-m-d-6*(s-m-d)/17) with h'|h' <;> rw [h'] <;> linarith

def rightInnerGroup (b s q : ℝ) : Prop :=
  let F := b+s-q
  let H := b+s+q-1
  0.0001 ≤ F ∧ b+q ≤ 0.9999 ∧ 2*b+s ≤ 0.9999 ∧ 2*b+q+2*s ≤ 1.9999 ∧
    3*F ≤ s ∧ s ≤ 2*H ∧
    b+q+4*s+2*max 0 (0.25-s)+max 0 (11*s/17-H) ≤ 1.9999

theorem quotient_transfer_box (hb : 0.354 ≤ b) (hB : b ≤ 0.355)
    (hs : 0.266 ≤ s) (hS : s ≤ 0.269) (hq : 0.561 ≤ q) (hQ : q ≤ 0.5625) :
    rightInnerGroup b s q ∧ 2 < b+q+4*s+7/96 := by
  unfold rightInnerGroup
  dsimp only
  rw [max_eq_left (by linarith : 0.25-s ≤ 0),
      max_eq_left (by linarith : 11*s/17-(b+s+q-1) ≤ 0)]
  repeat' apply And.intro
  all_goals linarith

end GoldbachCollab.MajorBridge
end
