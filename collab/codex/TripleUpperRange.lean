import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Note 307. Nonzero differences and a triple in the upper range. -/
namespace GoldbachCollab.MajorBridge

theorem trip_large_gcd (s g k f h : ℝ) :
    2*(s-g)+(k-f-g)+2*(h+g-s) = k-f+2*h-g := by linarith

theorem trip_small_gcd (s g k f h m : ℝ) :
    (k-f-g)+(s+g-m)+m+h = k-f+s+h := by linarith

theorem trip_mark {x q : ℝ} (hx : x ≤ 144/1000) (hq : q ≤ 17/32) :
    -2+7/96+2*q+6*x ≤ -5/10000 := by linarith

theorem trip_direct_low {n p e s : ℝ} (hn : n ≤ 514/1000)
    (hp : 4625/10000 ≤ p) (he : e ≤ 1/16)
    (hs : 144/1000 ≤ s) (hs' : 3*s ≤ n) :
    3*n-p+e-1-s ≤ -2/1000 ∧
    n+e+3/2*(s+e)-1+7/192+2/3*(1/4-(s+e)) ≤ -2/100 := by
  constructor <;> linarith

theorem trip_direct_high {n p e w : ℝ} (hn : n ≤ 53175/100000)
    (hp : 486/1000 ≤ p) (hq : p+e ≤ 17/32)
    (hw : n ≤ 3*w) (hw' : w ≤ n-2*(144/1000)) :
    3*n-p+e-1-w ≤ -2/100 ∧
    (206/1000 ≤ w → 3*n-p+2*e-1-w ≤ -6/1000) ∧
    (w ≤ 206/1000 → w+e ≤ 25125/100000) ∧ w ≤ 25125/100000 := by
  refine ⟨by linarith, fun h => ?_, fun h => ?_, by linarith⟩ <;> linarith

theorem trip_direct_high_spectral {n e t : ℝ}
    (hn : n ≤ 53175/100000) (he : e ≤ 4525/100000) (ht : t ≤ 25125/100000) :
    n+e+3/2*t-1+7/192+2/3*max 0 (1/4-t) ≤ -9/1000 := by
  rcases le_total 0 (1/4-t) with h|h
  · rw [max_eq_right h]
    linarith
  · rw [max_eq_left h]
    linarith

theorem trip_pair {r t w : ℝ} (hr : 144/1000 ≤ r) (ht : r ≤ t)
    (hw : t ≤ w) (hl : 514/1000 ≤ r+t+w) (hu : r+t+w ≤ 53175/100000) :
    3426/10000 ≤ t+w ∧ t+w ≤ 38775/100000 ∧
    r ≤ 17725/100000 ∧ t ≤ 194/1000 ∧
    (3775/10000 ≤ t+w → 33275/100000 ≤ w+r) ∧
    (w+r ≤ 3426/10000 → 1714/10000 ≤ t) ∧
    (3775/10000 ≤ w+r → 288/1000 ≤ r+t ∧ r+t ≤ 3085/10000) := by
  refine ⟨by linarith, by linarith, by linarith, by linarith, fun h => ?_,
          fun h => ?_, fun h => ⟨?_, ?_⟩⟩ <;> linarith

theorem trip_switch_in {a e p t : ℝ} (ha : a ≤ 194/1000) (he : e ≤ 1/16)
    (hp : p ≤ 486/1000) (ht : 7/100 ≤ t) (ht' : t ≤ 154/1000) :
    3*a+4*e+t-1+max 0 (1/2-2*(a+e))+max 0 (a+e+2*p-2*t-1)
      ≤ -9/1000 := by
  rcases le_total 0 (1/2-2*(a+e)) with h|h <;>
    rcases le_total 0 (a+e+2*p-2*t-1) with k|k
  · rw [max_eq_right h, max_eq_right k]
    linarith
  · rw [max_eq_right h, max_eq_left k]
    linarith
  · rw [max_eq_left h, max_eq_right k]
    linarith
  · rw [max_eq_left h, max_eq_left k]
    linarith

theorem trip_switch_out {a e t : ℝ} (ha : 144/1000 ≤ a) (ha' : a ≤ 194/1000)
    (he : e ≤ 1/16) (ht : t ≤ 7/100) :
    t+e-a ≤ -1/100 ∧ -1+7/64+1/4+2*a+t+e ≤ -12/100 := by
  constructor <;> linarith

theorem trip_divisor {p f z : ℝ} (hp : 4625/10000 ≤ p)
    (hf : f ≤ 154/1000) (hz : f ≤ z) (hz' : z ≤ 2*f) :
    f ≤ min z (p-z) ∧ min z (p-z) ≤ p/2 := by
  constructor
  · exact le_min hz (by linarith)
  · linarith [min_le_left z (p-z), min_le_right z (p-z)]

theorem trip_start {p b f : ℝ} (hp : p ≤ 486/1000)
    (hf : (3426/10000 ≤ b ∧ 1438/10000 ≤ f) ∨
            (33275/100000 ≤ b ∧ 154/1000 ≤ f)) :
    4/10000 ≤ b+f-p := by
  rcases hf with ⟨hb, hf⟩ | ⟨hb, hf⟩ <;> linarith

theorem trip_inner {b s q e : ℝ}
    (hb : 33275/100000 ≤ b) (hb' : b ≤ 38775/100000)
    (hs : s ≤ q-b+2/10000+e) (hq : q ≤ 17/32) (he : e ≤ 1/16) :
    s ≤ 2612/10000 ∧ 2*b+s ≤ 983/1000 ∧
    b+q+4*s+7/96+4/3*max 0 (1/4-s) ≤ 1983/1000 := by
  refine ⟨by linarith, by linarith, ?_⟩
  rcases le_total 0 (1/4-s) with h|h
  · rw [max_eq_right h]
    linarith
  · rw [max_eq_left h]
    linarith

theorem trip_middle {b s q : ℝ} (hq : q ≤ 17/32)
    (hs : s ≤ 243/1000) (hb : b ≤ 38775/100000)
    (h : b ≤ 3775/10000 ∨ s ≤ 203/1000) :
    2*b+s ≤ 998/1000 ∧ b+q+3*s+7/64+1/4 ≤ 1998/1000 := by
  rcases h with h|h <;> constructor <;> linarith

theorem trip_end {c s p e : ℝ} (hc : 288/1000 ≤ c)
    (hc' : c ≤ 3085/10000) (hs : 203/1000 ≤ s)
    (hs' : 2*s ≤ p) (hp : p ≤ 486/1000) (he : e ≤ 1/16)
    (hq : p+e ≤ 17/32) :
    5/1000 ≤ c+s-p ∧ 2*(c+e)+s ≤ 985/1000 ∧
    c+e+(p+e)+3*s+7/64+1/4 ≤ 1991/1000 := by
  repeat' first | apply And.intro | linarith

theorem trip_diagonal_zero {b s q : ℝ} (hd : 2*b+s ≤ 998/1000)
    (hs : s ≤ 2612/10000) (hq : q ≤ 17/32) :
    (b+s-q)+(b+s+q-1)-s ≤ -2/1000 ∧ 2*b+q+2*s-2 ≤ -2/10 := by
  constructor <;> linarith

end GoldbachCollab.MajorBridge
