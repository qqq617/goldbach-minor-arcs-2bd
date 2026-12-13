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


/-! Local identities and costs in notes 354–356. -/

theorem det_swap_fourier {u v i k c m g p : ℤ} (h : u*v-i*k=c*m) :
    (g*u+p*c)*(g*v-p*c)-g^2*i*k =
        c*(g^2*m+p*g*(v-u)-p^2*c) := by
  linear_combination g^2*h

theorem det_swap_stationary {b k z t m : ℝ} (h : z*(1-k^2)=m) :
    z*b*(t^2+1-2*k*t)=z*b*(t-k)^2+m*b := by
  linear_combination b*h

theorem det_swap_additive {g i r n a l d q z : ℤ}
    (hr : r*d-q=g^2*i*z) (hn : n-a*r=g*l) :
    (n-a*r)*d+a*q = n*d-a*g^2*i*z ∧
    (n-a*r)*(d+g^2*i)+a*q=(n-a*r)*d+a*q+g^3*i*l := by
  constructor
  · linear_combination -a*hr
  · linear_combination g^2*i*hn

theorem det_swap_shift (B x : ℤ) :
    (1-B*x)*(1+B*x)+B^2*x^2=1 := by ring

theorem det_swap_coset {c h i j g v u w : ℤ}
    (hc : c=g*h) (hi : i=h*j+g*v) (hu : j=u+g*w) :
    c*i-c*h*u=g^2*(h*(h*w+v)) := by
  rw [hi, hu, hc]
  ring

theorem det_swap_hecke {a b s r d t n f g : ℤ} (ha : a*b=n)
    (hd : d*t=n) (hf : f*t=b-g*s) :
    a*f*t-d*t= -a*g*s ∧
    a*f*t+g*(a*s+r)=n+g*r := by
  rw [mul_assoc a f t, hf, hd, ← ha]
  constructor <;> ring

def detBlock (t T : ℝ) := max 0 (t-1) + 7/32*(T-t)

theorem det_swap_chord {w t T d : ℝ}
    (hw : 0 ≤ w) (hw' : w ≤ 1) (hd : 0 ≤ d)
    (ht : w ≤ t) (hT : t ≤ T) (hu : T ≤ 2+d) :
    (2-w)*detBlock t T ≤ T-w+(1-w)*d := by
  have h₁ := mul_nonneg (show 0 ≤ 1-w by linarith) hd
  have h₂ := mul_nonneg (show 0 ≤ 1-7/32*(2-w) by linarith)
    (sub_nonneg.mpr hT)
  have h₃ := mul_nonneg (show 0 ≤ 1-w by linarith)
    (show 0 ≤ 2+d-t by linarith)
  unfold detBlock
  rcases max_choice 0 (t-1) with h|h <;> rw [h] <;> linarith

theorem det_swap_unit {T t : ℝ} (ht : 0 ≤ t) (hT : t ≤ T) (hu : T ≤ 2) :
    detBlock t T ≤ 1 := by
  unfold detBlock
  rcases max_choice 0 (t-1) with h|h <;> rw [h] <;> linarith

def detCost (d h v z m n j M N J w : ℝ) : ℝ :=
  -4-2*d+h-v-(1-7/32)*z+2*w+max 0 (v-1)+max 0 (j+v-4)+
  detBlock m M+detBlock n N+detBlock j J

theorem det_swap_cost {d b h v z m n j M N J w : ℝ}
    (hd : 0 ≤ d) (hb : 0 ≤ b) (hh : 0 ≤ h) (hz : 0 ≤ z)
    (hl : h+v+z ≤ 2) (hw : 0 ≤ w) (hw' : w ≤ 1) (hv : w ≤ v)
    (hm : w ≤ m) (hn : w ≤ n) (hj : w ≤ j)
    (hm' : m ≤ M) (hn' : n ≤ N) (hj' : j ≤ J)
    (hM : M ≤ 2) (hN : N ≤ 2) (hJ : J=2+d-b) (hs : M+N+J ≤ 6+2*d-h) :
    detCost d h v z m n j M N J w ≤ 0 := by
  rcases le_total (j+v) 4 with h₀|h₀
  · have ha := det_swap_chord hw hw' le_rfl hm hm' (show M ≤ 2+0 by linarith)
    have hc := det_swap_chord hw hw' le_rfl hn hn' (show N ≤ 2+0 by linarith)
    have he := det_swap_chord hw hw' le_rfl hv le_rfl (show v ≤ 2+0 by linarith)
    have hf := det_swap_chord hw hw' hd hj hj' (show J ≤ 2+d by linarith)
    have hp := mul_nonneg (show 0 ≤ 1-w by linarith)
      (show 0 ≤ 2-2*w-h+v+d by linarith)
    have hz' := mul_nonneg (show 0 ≤ 2-w by linarith) hz
    have ht : 0 < 2-w := by linarith
    unfold detBlock at he
    unfold detCost
    rw [max_eq_left (show j+v-4 ≤ 0 by linarith)]
    apply le_of_mul_le_mul_left _ ht
    linarith
  · have ha := det_swap_unit (show 0 ≤ m by linarith) hm' hM
    have hc := det_swap_unit (show 0 ≤ n by linarith) hn' hN
    have he : detBlock j J ≤ 1+d-b := by
      unfold detBlock
      rw [max_eq_right (show 0 ≤ j-1 by linarith)]
      linarith
    unfold detCost
    rw [max_eq_right (show 0 ≤ j+v-4 by linarith)]
    rcases max_choice 0 (v-1) with ht|ht <;> rw [ht] <;> linarith

theorem det_swap_small {x q : ℝ} (hg : 8*x ≤ q) :
    3*x+(7/64-1/2)*q ≤ -q/64 := by linarith

end GoldbachCollab.MajorBridge
end
