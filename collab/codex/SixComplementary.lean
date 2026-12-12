import TripleUpperRange

/-! Note 309. The movable auxiliary exponent and complementary triples. -/
namespace GoldbachCollab.MajorBridge

theorem six_high_aux {n s q : ℝ} (hq : 17/32 ≤ q) (hq' : q ≤ 9/16)
    (hn : q+2/10000 ≤ n) (hn' : n ≤ 3/5) (hs : 1336/10000 ≤ s)
    (hs' : 3*s ≤ n) (hd : n-s+q ≤ 9998/10000) :
    let r := max 0 (2*n-s-1)+1/10000
    1/10000 ≤ r ∧ r ≤ 666/10000 ∧
    n-q-r ≥ 1/10000 ∧ n-q ≤ 6875/100000 ∧
    2*n-s-1-r ≤ -1/10000 ∧ s+r ≤ 2001/10000 ∧
    n-q+r ≤ n-s-1/5 ∧
    n-q-r+(n+q-1)/2-s ≤ -3/100 ∧ n+q-1-s ≤ -2/10000 ∧
    7/64-1+(n+q)/2+3/2*(s+r) ≤ -92/10000 ∧
    7/64-1/2+3/2*(s+r)+7/64*(n+q-1+s+r) ≤ -5/100 := by
  dsimp
  rcases le_total 0 (2*n-s-1) with h|h
  · rw [max_eq_right h]
    repeat' first | apply And.intro | linarith
  · rw [max_eq_left h]
    repeat' first | apply And.intro | linarith

theorem six_low_mark {x q : ℝ} (hx : x ≤ 1379/10000) (hq : q ≤ 1099/2000) :
    -2+7/96+2*q+6*x ≤ -3/10000 := by linarith

theorem six_high_apply {n s q : ℝ} (hq : q ≤ 1099/2000)
    (hn : n+3*(1379/10000) ≤ 1) (hs : 1379/10000 ≤ s) :
    n ≤ 5863/10000 ∧ n-s+q ≤ 9979/10000 := by
  constructor <;> linarith

theorem six_midpoint {n s p e : ℝ} (hn : n ≤ 5185/10000)
    (hp : 1-n-2/100000 ≤ p) (he : e ≤ 1/16)
    (hs : 1379/10000 ≤ s) (hs' : 3*s ≤ n) :
    3*n-p+e-1-s ≤ -13/10000 ∧ s+e ≤ 23534/100000 ∧
    n+e+3/2*(s+e)-1+7/192+2/3*(1/4-s-e) ≤ -19/1000 := by
  repeat' first | apply And.intro | linarith

theorem six_gaps {x y z t u w : ℝ}
    (hx : 1379/10000 ≤ x) (hy : y ≤ z) (hz : z ≤ t) (ht : t ≤ u) (hu : u ≤ w)
    (ha : 99999/100000 ≤ x+y+z+t+u+w) (hb : x+y+z+t+u+w ≤ 1)
    (hd : x ≤ y) (hc : t+u+w ≤ 5497/10000) :
    y-x ≤ 3452/100000 ∧ t-z ≤ 332/10000 ∧
    15009/100000 ≤ z ∧ t ≤ 18324/100000 ∧
    49999/100000 ≤ y+t+w := by
  repeat' first | apply And.intro | linarith

theorem six_exchange {x y z t w : ℝ} (hy : y-x ≤ 3452/100000)
    (ht : t-z ≤ 332/10000) (hh : 49999/100000 ≤ y+t+w)
    (h₁ : y+t+w ≤ 4815/10000 ∨ 5185/10000 ≤ y+t+w)
    (h₂ : x+t+w ≤ 4815/10000 ∨ 5185/10000 ≤ x+t+w)
    (h₃ : x+z+w ≤ 4815/10000 ∨ 5185/10000 ≤ x+z+w) :
    5185/10000 ≤ x+z+w := by
  rcases h₁ with h₁|h₁
  · linarith
  rcases h₂ with h₂|h₂
  · linarith
  rcases h₃ with h₃|h₃ <;> linarith

theorem six_pair_data {x y z t u w : ℝ} (hx : x ≤ y) (hy : y ≤ z)
    (hz : z ≤ t) (ht : t ≤ u)
    (ha : 99999/100000 ≤ x+y+z+t+u+w) (hb : x+y+z+t+u+w ≤ 1)
    (hc : t+u+w ≤ 5497/10000) (hm : 5185/10000 ≤ x+z+w) :
    x ≤ 1605/10000 ∧ 358/1000 ≤ z+w ∧ z+w ≤ 39961/100000 ∧
    z+w-9941/100000 ≤ x+y ∧ 2*(x+y) ≤ 1-(z+w) ∧
    2*(z+w)-5497/10000 ≤ w ∧ w ≤ 24952/100000 := by
  repeat' first | apply And.intro | linarith

theorem six_switch_short {p a b : ℝ} (hp : 46875/100000 ≤ p)
    (hp' : p ≤ 1/2) (ha : 15009/100000 ≤ a) (hb : 358/1000 ≤ b) :
    3*(148/1000) ≤ p-2/100 ∧ 148/1000 ≤ a-2/1000 ∧
    6/1000 ≤ b+148/1000-p := by
  repeat' first | apply And.intro | linarith

theorem six_switch_long {p e b w : ℝ} (he : e ≤ 1/16) (hp : 46875/100000 ≤ p)
    (hq : p+e ≤ 1099/2000) (hb : 3876/10000 ≤ b) (hw : 2*b-5497/10000 ≤ w) :
    let f := max (148/1000) (p+e-b+2/10000)
    f ≤ 1621/10000 ∧ 3*f ≤ p-7/10000 ∧ f+e ≤ w-9/10000 ∧
    p+e-b+2/10000 ≤ f := by
  dsimp
  rcases le_total (148/1000 : ℝ) (p+e-b+2/10000) with h|h
  · rw [max_eq_right h]
    repeat' first | apply And.intro | linarith
  · rw [max_eq_left h]
    repeat' first | apply And.intro | linarith

theorem six_first_fourth {a e t : ℝ} (ha : a ≤ 1/4)
    (he : e ≤ 1/16) (ht : t ≤ 7/100) :
    -1+7/64+1/4+2*a+t+e ≤ -8/1000 := by linarith

theorem six_short_spectrum {p e a t : ℝ} (he : e ≤ 1/16)
    (hq : p+e ≤ 1099/2000) (ha : a ≤ 18324/100000)
    (ht : 7/100 ≤ t) (ht' : t ≤ 148/1000) :
    3*a+4*e+t-1+max 0 (1/2-2*(a+e))+max 0 (a+e+2*p-2*t-1)
      ≤ -4/100 := by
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

theorem six_long_spectrum {p e a t : ℝ} (he : e ≤ 1/16) (hp : p ≤ 1/2)
    (hq : p+e ≤ 1099/2000) (ha : a ≤ 1/4)
    (ht : 7/100 ≤ t) (ht' : t ≤ 1621/10000) :
    3*a+e+t-1+max 0 (1/2-2*a)+max 0 (a+2*p-2*t-1) ≤ -2/100 := by
  rw [max_eq_right (show 0 ≤ 1/2-2*a by linarith)]
  rcases le_total 0 (a+2*p-2*t-1) with h|h
  · rw [max_eq_right h]
    linarith
  · rw [max_eq_left h]
    linarith

theorem six_inner {b p e d : ℝ} (hb : 358/1000 ≤ b) (hb' : b ≤ 3876/10000)
    (hp : p ≤ 1/2) (he : e ≤ 1/16) (hq : p+e ≤ 1099/2000)
    (hd : 148/1000 ≤ d) (hd' : d ≤ p+e-b+1/10000) :
    6/1000 ≤ b+(d+e)-(p+e) ∧ d+e ≤ 2541/10000 ∧
    2*b+(d+e) ≤ 9997/10000 ∧
    b+(p+e)+4*(d+e)+7/96+4/3*max 0 (1/4-(d+e)) ≤ 1997/1000 := by
  refine ⟨by linarith, by linarith, by linarith, ?_⟩
  rcases le_total 0 (1/4-(d+e)) with h|h
  · rw [max_eq_right h]
    linarith
  · rw [max_eq_left h]
    linarith

theorem six_middle {b q d : ℝ} (hq : q ≤ 1099/2000) (hd : d ≤ 1/4)
    (hn : q-b+1/10000 ≤ d) (ha : 2*b+d ≤ 9998/10000) :
    1/10000 ≤ b+d-q ∧ b+q+4*d+7/96+4/3*(1/4-d) ≤ 19974/10000 := by
  constructor <;> linarith

theorem six_last {b c p e d : ℝ} (hb : b ≤ 39961/100000)
    (hc : b-9941/100000 ≤ c) (hc' : 2*c ≤ 1-b)
    (hp : p ≤ 1/2) (he : e ≤ 1/16) (hq : p+e ≤ 1099/2000)
    (hd : 2*d ≤ p) (ha : 9998/10000 ≤ 2*b+d) :
    78/100000 ≤ (c+e)+d-(p+e) ∧ 2*(c+e)+d ≤ 9936/10000 ∧
    c+e+(p+e)+4*d+7/96+4/3*(1/4-d) ≤ 19845/10000 := by
  repeat' first | apply And.intro | linarith

end GoldbachCollab.MajorBridge
