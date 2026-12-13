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


/-! Arithmetic events and the positive excess in 415. -/

theorem upprog_cong (A r c d s Y b j : ℤ)
    (he : d*b ≡ -A*r [ZMOD c]) (hj : s*Y = b+c*j) :
    d*s*Y ≡ -A*r [ZMOD c] := by
  rw [mul_assoc, hj]
  apply Int.ModEq.trans _ he
  rw [Int.modEq_iff_dvd]
  exact ⟨-d*j, by ring⟩

theorem upprog_event (c s Y b j : ℕ)
    (hj : s*Y = b+c*j) : s ∣ b+c*j := ⟨Y, hj.symm⟩

theorem upprog_uniq (c s b j k : ℕ)
    (hc : Nat.Coprime s c) (he : s ∣ b+c*j) (he' : s ∣ b+c*k)
    (hj : j ≤ k) (hk : k-j < s) : j = k := by
  have hh : s ∣ c*(k-j) := by
    rw [Nat.mul_sub]
    simpa only [Nat.add_sub_add_left] using Nat.dvd_sub he' he
  have hd := hc.dvd_of_dvd_mul_left hh
  have h0 : k-j = 0 := by
    by_contra h
    exact (not_le.mpr hk) (Nat.le_of_dvd (Nat.pos_of_ne_zero h) hd)
  exact le_antisymm hj (Nat.sub_eq_zero_iff_le.mp h0)

theorem upprog_rectangle (N M g h E : ℝ) (hg : 0 ≤ g) (he : N-M ≤ E) :
    g*N-h*M ≤ g*E+(g-h)*M := by
  nlinarith [mul_le_mul_of_nonneg_left he hg]

theorem upprog_enlarge (N M N' M' d E : ℝ)
    (hn : N ≤ N') (hm : M' ≤ M+d) (hd : 0 ≤ d) (he : max (N'-M') 0 ≤ E) :
    max (N-M) 0 ≤ E+d := by
  have h := max_le_iff.mp he
  apply max_le <;> linarith

theorem upprog_onesided (b d t E : ℝ)
    (hd : 0 ≤ d) (hb : b ≤ t) (he : max (t-d) 0 ≤ E) :
    max b 0 ≤ d+E := by
  have h := max_le_iff.mp he
  apply max_le <;> linarith

theorem upprog_square (a b d : ℝ) (hd : 0 ≤ d) (ha : d < a)
    (hb : a ≤ b+d/2) : a^2 ≤ 4*b^2 := by
  have hh : 0 ≤ (2*b-a)*(2*b+a) :=
    mul_nonneg (by linarith) (by linarith)
  nlinarith

theorem upprog_high (a b : ℝ) (hb : 0 ≤ b) (ha : b < a) :
    a*b ≤ a^2 := by
  nlinarith

theorem upprog_scale (C D X A S T F V H : ℝ)
    (hx : X*D*T = A) (hc : C = X*H)
    (hs : S = F*T) (hv : V*H = S) (hf : F ≠ 0) :
    C*D*(V/F) = A := by
  rw [← hx, hc]
  field_simp
  linear_combination X*D*hv + X*D*hs

theorem upprog_three (x y z p e g h d : ℝ)
    (hx : 0.22999 ≤ x) (hxy : x ≤ y) (hyz : y ≤ z) (_hz : z ≤ 0.23001)
    (hp : 0.49999 ≤ p) (hp' : p ≤ 0.5)
    (he : 0.06249 ≤ e) (he' : e ≤ 0.0625)
    (hg : 0 ≤ g) (hg' : g ≤ 0.006)
    (hh : h = 2*(p+e)-y-z-p-g)
    (hd : d = 1-x-y-z+e-g) :
    d+x+(x-h)-3*x ≤ -0.02246 ∧ x-h > 0.0649 ∧ e-g > 0.056 := by
  repeat' apply And.intro
  all_goals linarith

end GoldbachCollab.MajorBridge
end
