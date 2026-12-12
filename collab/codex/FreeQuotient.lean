import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Data.Nat.GCD.Basic

/-! Note 305. Products, common multiples, and exponents in the sum over f. -/
namespace GoldbachCollab.MajorBridge

theorem fq_common {g w k : ℕ} (hg : g ∣ k) (hw : w ∣ k) : Nat.lcm g w ∣ k :=
  Nat.lcm_dvd hg hw

theorem fq_step_size (g w : ℕ) : Nat.gcd g w * Nat.lcm g w = g*w :=
  Nat.gcd_mul_lcm g w

theorem fq_split (v₁ v₂ d r n : ℕ) :
    (v₁*d*r)*(v₂*d*n) = (v₁*v₂)*d^2*(r*n) := by ring

theorem fq_hecke_step {x y z D a p : ℕ} (hD : x*D^2 = p)
    (ha : z*a^2 = x*y) : z*(D*a)^2 = p*y := by
  rw [show z*(D*a)^2 = (z*a^2)*D^2 by ring, ha, ← hD]
  ring

theorem fq_line_count (s h r g w b : ℝ) :
    (s+h-r-w-g+b)+(s+g-h)=2*s-r-w+b := by linarith

theorem fq_dual_cost {s h r w d f : ℝ} (hr : 0 ≤ r)
    (hd : d ≤ w) (hf : d ≤ f) (ht : r+w ≤ h) (hs : f+8*s/25 ≤ h) :
    -(r+w)+d+7*r/32 ≤ 0 ∧ s/4+(r+w)/8-9*h/8+d+7*r/32 ≤ 0 := by
  constructor <;> linarith

theorem fq_dual_endpoint : (8/25 : ℝ)*(1-7/32)=1/4 := by norm_num

theorem fq_holder_seven (x g : ℝ) :
    (1-1/7)*(2*x)+(2*(7/64)+7*g)/7 = 2*((6/7)*x+1/64)+g := by linarith

theorem fq_bad_indices (s : ℝ) :
    7/64 ≤ s/2+1/64+(6/7)*max 0 (1/4-s) := by
  linarith [le_max_left (0 : ℝ) (1/4-s), le_max_right (0 : ℝ) (1/4-s)]

theorem fq_mixed_norm (g v d r j l h : ℝ) :
    (g-v-d)/2+l+j/2+h-7*r/64-d/2+7*r/64 =
      (g+j)/2+h+l-v/2-d := by linarith

theorem fq_second_square (b s q l : ℝ) :
    2 * (b+s+q-1+(b+s-q+s)/2-b+l) = -2+b+q+4*s+2*l := by linarith

theorem fq_prime_band {b s q : ℝ} (hb : 362/1000 ≤ b) (hb' : b ≤ 3745/10000)
    (hs : 245/1000 ≤ s) (hs' : s ≤ 1/4)
    (hq : 555/1000 ≤ q) (hq' : q ≤ 9/16) :
    4/100 ≤ b+s-q ∧ 7*(b+s-q) ≤ 2*s ∧
    b+s-q + 8*s/25 ≤ b+s+q-1 ∧
    2*b+s ≤ 999/1000 ∧
    -2+b+q+4*s+1/32+12/7*(1/4-s) ≤ -31/1000 := by
  repeat' first | apply And.intro | linarith

end GoldbachCollab.MajorBridge
