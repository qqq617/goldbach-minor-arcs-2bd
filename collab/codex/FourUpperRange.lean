import ShortPrimeMiddlePair
import TripleUpperRange

/-! Note 308. The remaining closed bands for four left primes. -/
namespace GoldbachCollab.MajorBridge

theorem fu_large_middle {n s x q : ℝ} (hs : 2*s ≤ n)
    (hn : n ≤ 2*(1-x)/3) (hh : 0 ≤ n+q-1)
    (hp : 21/40 ≤ q) (hq : q ≤ 529/1000)
    (he : 173/1000 ≤ x ∨ 2-3/10000 ≤ 2*q+6*x+7/96) :
    MiddleSpec n s q 0 ≤ -(8/10000) := by
  have hm : max 0 (1/4+(n-q+0)/4-s) ≤ n/2-s := max_le (by linarith) (by linarith)
  have ha := middle_loss_alternative s (n+q+0-1)
  unfold MiddleSpec
  have hx : 2-3/10000 ≤ 2*q+6*x+7/96 := by
    rcases he with h|h <;> linarith
  have hbound : max 0 (max ((10*s-27*(n+q+0-1))/134) ((20*s-67*(n+q+0-1))/134)) ≤
      1-3*n/2-s/2-8/10000 :=
    max_le (by linarith) (max_le (by linarith) (by linarith))
  linarith

theorem fu_extended_spectral {n s q r : ℝ}
    (h : n+r ≤ 59/100) (hl : 234/1000 ≤ s) (hs : s ≤ 271/1000)
    (hp : 21/40 ≤ q) :
    MiddleSpec n s q r ≤ -35/10000 ∧
    7/64+(n-q+r)+(n+q+r-1)/2-s ≤ -1/10000 := by
  constructor
  · have ha := middle_loss_alternative s (n+q+r-1)
    unfold MiddleSpec
    have hm : max 0 (max ((10*s-27*(n+q+r-1))/134) ((20*s-67*(n+q+r-1))/134)) ≤
        1-n-r-3*s/2-max 0 (1/4+(n-q+r)/4-s)-35/10000 := by
      rcases le_total 0 (1/4+(n-q+r)/4-s) with h₁|h₁
      · rw [max_eq_right h₁]
        exact max_le (by linarith) (max_le (by linarith) (by linarith))
      · rw [max_eq_left h₁]
        exact max_le (by linarith) (max_le (by linarith) (by linarith))
    linarith
  · linarith

theorem fu_upper_band {n q p : ℝ} (hn : n ≤ q+1/10000)
    (hq : q ≤ 529/1000) (hp : 1-n-2/100000 ≤ p) :
    47088/100000 ≤ p ∧ q-p ≤ 5812/100000 ∧
    n+q-p ≤ 58722/100000 ∧
    3*n-p+2*(q-p)-1 ≤ 23266/100000 := by
  repeat' first | apply And.intro | linarith

theorem fu_high_p {n q p s : ℝ} (hn : n ≤ 5291/10000)
    (hq : q ≤ 529/1000) (hp : 486/1000 ≤ p) (hs : n-3775/10000 ≤ s) :
    3*n-p+(q-p)-1-s ≤ -7/1000 ∧
    (206/1000 ≤ s → 3*n-p+2*(q-p)-1-s ≤ -18/1000) := by
  exact ⟨by linarith, fun h => by linarith⟩

theorem fu_switch {a e p t : ℝ} (ha : a ≤ 205/1000) (he : e ≤ 5812/100000)
    (hp : p+e ≤ 529/1000) (ht : 7/100 ≤ t) (ht' : t ≤ 157/1000)
    (h : 3*a+4*e+t ≤ 9996/10000) :
    3*a+4*e+t-1+max 0 (1/2-2*(a+e))+max 0 (a+e+2*p-2*t-1)
      ≤ -4/10000 := by
  rcases le_total 0 (1/2-2*(a+e)) with h₁|h₁ <;>
    rcases le_total 0 (a+e+2*p-2*t-1) with h₂|h₂
  · rw [max_eq_right h₁, max_eq_right h₂]
    linarith
  · rw [max_eq_right h₁, max_eq_left h₂]
    linarith
  · rw [max_eq_left h₁, max_eq_right h₂]
    linarith
  · rw [max_eq_left h₁, max_eq_left h₂]
    linarith

theorem fu_small_base {b q e s : ℝ} (hb : 319/1000 ≤ b)
    (hb' : b ≤ 33275/100000) (hq : q ≤ 529/1000)
    (he : e ≤ 5812/100000) (hs : s ≤ q-b+2/10000) :
    2*(b+e)+s ≤ 979/1000 ∧
    b+e+q+3*s+7/64+1/4 ≤ 1897/1000 := by
  constructor <;> linarith

theorem fu_outer_switch {x w p q : ℝ}
    (hx : 144/1000 ≤ x) (hx' : x ≤ 205/1000)
    (hn' : x+w ≤ 5291/10000)
    (hp : 1-(x+w)-2/100000 ≤ p) (hq : q ≤ 529/1000)
    (hd : x ≤ 3*(x+w)-p+2*(q-p)-1+1/1000) :
    let f := max (1436/10000) (p-w+4/10000)
    319/1000 ≤ w ∧ 3*f+5/10000 ≤ p ∧ f ≤ 157/1000 ∧
    f+2/10000 ≤ x ∧ 3*x+4*(q-p)+f ≤ 996/1000 ∧ 4/10000 ≤ w+f-p := by
  dsimp
  rcases le_total (1436/10000 : ℝ) (p-w+4/10000) with h|h
  · rw [max_eq_right h]
    repeat' first | apply And.intro | linarith
  · rw [max_eq_left h]
    repeat' first | apply And.intro | linarith

theorem fu_outer_alternate {x y z w p q : ℝ} (hx : 205/1000 ≤ x) (hy : x ≤ y)
    (hz : y ≤ z) (ht : x+y+z+w ≤ 1) (ht' : 99999/100000 ≤ x+y+z+w)
    (hn : x+w ≤ 5291/10000) (hp : 1-(x+w)-2/100000 ≤ p)
    (hq : q ≤ 529/1000) (hl : 21/40 ≤ q)
    (hd : x ≤ 3*(x+w)-p+2*(q-p)-1+1/1000) :
    2354/10000 ≤ z ∧ z ≤ 271/1000 ∧ q+18/10000 ≤ z+w ∧
    z+w ≤ 59/100 ∧ 3*(z+w)-q-1-z ≤ -2/100 := by
  repeat' first | apply And.intro | linarith

theorem fu_mid_alt {y w q : ℝ} (hy : y ≤ 234/1000) (hw : w ≤ 342/1000)
    (hq : 21/40 ≤ q) :
    3*(y+w)-q-1-y ≤ -3/100 ∧
    y+w+3*y/2-1+7/192+2/3*max 0 (1/4-y) ≤ -2/100 := by
  rw [max_eq_right (by linarith : (0:ℝ) ≤ 1/4-y)]
  constructor <;> linarith

theorem fu_mid_ranges {x y z w : ℝ} (hx : 144/1000 ≤ x)
    (ht : 99999/100000 ≤ x+y+z+w) (ht' : x+y+z+w ≤ 1)
    (hn : 514/1000 ≤ y+z) (hn' : y+z ≤ 5291/10000)
    (hv : y+w ≤ 5291/10000) (hz : z ≤ w) :
    172/1000 ≤ y ∧ w ≤ 342/1000 ∧ y-x ≤ 5821/100000 ∧
    (33275/100000 ≤ w → y ≤ 19635/100000) ∧
    (w ≤ 33275/100000 → 33449/100000 ≤ x+y ∧ 18125/100000 ≤ y) ∧
    (205/1000 ≤ y → 35179/100000 ≤ x+y) := by
  refine ⟨by linarith, by linarith, by linarith, fun h => ?_,
    fun h => ⟨?_,?_⟩, fun h => ?_⟩ <;> linarith

theorem fu_mid_wide {x y z w p q : ℝ} (ht : x+y+z+w ≤ 1)
    (hn : y+z ≤ 5291/10000) (hv : y+w ≤ 5291/10000)
    (hz : z ≤ w) (hb : 3775/10000 ≤ x+y)
    (hs : y-x ≤ 5821/100000) (hp : 1-(y+z)-2/100000 ≤ p)
    (hq : q ≤ 529/1000) (hd : y ≤ 3*(y+z)-p+2*(q-p)-1+1/1000) :
    1596/10000 ≤ x ∧ x ≤ 17546/100000 ∧
    w ≤ 315/1000 ∧ x+y ≤ 40912/100000 ∧
    p-w+3/10000 ≤ 176/1000 ∧ 2*(x+y)+p-w+3/10000 ≤ 994/1000 := by
  repeat' first | apply And.intro | linarith

theorem fu_mid_wide_end {w p q d : ℝ} (hw : w ≤ 315/1000)
    (hp : 47088/100000 ≤ p) (hp' : p ≤ 486/1000)
    (hq : q ≤ 529/1000) (hd : 2*d ≤ p) :
    2*(w+q-p)+d ≤ 982/1000 ∧
    w+q-p+q+3*d+7/64+1/4 ≤ 1976/1000 := by
  constructor <;> linarith

end GoldbachCollab.MajorBridge
