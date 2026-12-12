import SixComplementary

/-! Note 310. High modulus, seven slots and the two remaining six-slot shapes. -/
namespace GoldbachCollab.MajorBridge

theorem seven_aux {n s q : ℝ} (hq : 17/32 ≤ q) (hq' : q ≤ 9/16)
    (hn : q+2/10000 ≤ n) (hn' : n ≤ 3/5) (hs : 1336/10000 ≤ s)
    (hs' : s ≤ 205/1000) (hd : n-s+q ≤ 9998/10000) :
    let r := max 0 (2*n-s-1)+1/10000
    1/10000 ≤ r ∧ r ≤ 666/10000 ∧
    n-q-r ≥ 1/10000 ∧ n-q ≤ 6875/100000 ∧
    2*n-s-1-r ≤ -1/10000 ∧ s+r ≤ 2051/10000 ∧
    n-q+r ≤ n-s-19/100 ∧
    n-q-r+(n+q-1)/2-s ≤ -3/100 ∧ n+q-1-s ≤ -2/10000 ∧
    7/64-1+(n+q)/2+3/2*(s+r) ≤ -17/10000 ∧
    7/64-1/2+3/2*(s+r)+7/64*(n+q-1+s+r) ≤ -42/1000 := by
  dsimp
  rcases le_total 0 (2*n-s-1) with h|h
  · rw [max_eq_right h]
    repeat' first | apply And.intro | linarith
  · rw [max_eq_left h]
    repeat' first | apply And.intro | linarith

theorem seven_cross {a b c d e f s q : ℝ}
    (ha : 1336/10000 ≤ a) (hab : a ≤ b) (hbc : b ≤ c)
    (hcd : c ≤ d) (hde : d ≤ e) (hef : e ≤ f) (hfs : f ≤ s)
    (hl : 99999/100000 ≤ a+b+c+d+e+f+s) (hu : a+b+c+d+e+f+s ≤ 1)
    (hq : q ≤ 9/16) :
    s ≤ 1984/10000 ∧
    ∃ D : ℝ, (D = a+b+c ∨ D = b+c+d ∨ D = c+d+e) ∧
      q+2/10000 ≤ D+s ∧ D+s ≤ 5992/10000 ∧ D ≤ 4291/10000 ∧
      D+q ≤ 9916/10000 := by
  refine ⟨by linarith, ?_⟩
  by_cases h₁ : q+2/10000 ≤ a+b+c+s
  · refine ⟨a+b+c, Or.inl rfl, h₁, ?_, ?_, ?_⟩ <;> linarith
  by_cases h₂ : q+2/10000 ≤ b+c+d+s
  · refine ⟨b+c+d, Or.inr (Or.inl rfl), h₂, ?_, ?_, ?_⟩ <;> linarith
  have h₃ : 56679/100000 ≤ c+d+e+s := by linarith
  refine ⟨c+d+e, Or.inr (Or.inr rfl), ?_, ?_, ?_, ?_⟩ <;> linarith

theorem six_new_floor {x q : ℝ} (hx : 1336/10000 ≤ x)
    (hq : 1099/2000 ≤ q) (hk : 2-3/10000 ≤ 2*q+6*x+7/96) :
    6874/10000 ≤ q+x ∧
    3*max (520/1000) ((1008/1000+q)/3)-1-q+2*(1/16)-x ≤ -6/10000 := by
  rcases le_total (520/1000 : ℝ) ((1008/1000+q)/3) with h|h
  · rw [max_eq_right h]
    constructor <;> linarith
  · rw [max_eq_left h]
    constructor <;> linarith

theorem six_growing_cut {q : ℝ} (hq : q ≤ 9/16) :
    let m := max (520/1000) ((1008/1000+q)/3)
    52/100 ≤ m ∧ m ≤ 5235/10000 ∧
    2*q-1+41/100000 ≤ 3*(2*m-1)-155/10000 := by
  dsimp
  rcases le_total (520/1000 : ℝ) ((1008/1000+q)/3) with h|h
  · rw [max_eq_right h]
    repeat' first | apply And.intro | linarith
  · rw [max_eq_left h]
    repeat' first | apply And.intro | linarith

theorem six_close_spectral {s n e : ℝ} (hs : 3*s ≤ n)
    (hn : n ≤ 5235/10000) (he : e ≤ 1/16) :
    s+e ≤ 237/1000 ∧
    n+e+3/2*(s+e)-1+7/192+2/3*(1/4-s-e) ≤ -13/1000 := by
  constructor <;> linarith

theorem six_span {x t u w q : ℝ} (hx : 1336/10000 ≤ x)
    (hu : x ≤ t) (hw : t+u+w ≤ 1-3*x)
    (hd : 1-q-2/10000 ≤ u+w) (hq : q ≤ 9/16) :
    q+8/1000 ≤ x+u+w ∧ x+u+w ≤ 5992/10000 := by
  constructor <;> linarith

theorem six_outer_shape {x y z t u w q : ℝ}
    (hy : x ≤ y) (hz : y ≤ z)
    (ht : z ≤ t) (hu : t ≤ u) (hq : q ≤ 9/16)
    (ha : x+y+z+t+u+w ≤ 1)
    (hd : 1-q-2/10000 ≤ x+w) (hk : 2-3/10000 ≤ 2*q+6*x+7/96) :
    y+z+t+u ≤ q+2/10000 ∧ 5504/10000 ≤ q ∧ u ≤ 1619/10000 ∧
    2966/10000 ≤ w ∧ w ≤ 332/1000 := by
  repeat' first | apply And.intro | linarith

theorem six_two_large {x y z t u w : ℝ}
    (hx : 1336/10000 ≤ x) (hy : x ≤ y) (hz : y ≤ z)
    (ht : z ≤ t) (hu : 205/1000 ≤ u)
    (ha : x+y+z+t+u+w ≤ 1)
    (hm : 52/100 ≤ x+y+w) :
    x+y+w ≤ 5278/10000 ∧ 23865/100000 ≤ w ∧ w ≤ 2606/10000 ∧
    w ≤ x+y := by
  repeat' first | apply And.intro | linarith

theorem six_near_lower {x y u w q : ℝ} (hx : 1336/10000 ≤ x)
    (hy : x ≤ y) (hw : u ≤ w) (hq : q ≤ 9/16)
    (hd : 1-q-2/10000 ≤ u+w) : 48585/100000 ≤ x+y+w := by linarith

theorem six_two_spectrum {n s p e : ℝ} (hn : 52/100 ≤ n)
    (hn' : n ≤ 5278/10000) (hs : 23865/100000 ≤ s)
    (hs' : s ≤ 2606/10000) (hp : p ≤ 1/2)
    (hq : 1099/2000 ≤ p+e) (hq' : p+e ≤ 9/16) (he : e ≤ 1/16) :
    let h := n+p+2*e-1
    let f := n-p
    2/100 ≤ f ∧ f ≤ 408/10000 ∧ 119/1000 ≤ h ∧ h ≤ 1528/10000 ∧
    2*f+h-s ≤ -17/1000 ∧ 7/64+f+h/2-s ≤ -12/1000 ∧
    10*s-27*h ≤ 0 ∧ s/4 ≤ h ∧
    n+e+3/2*s-1+max 0 (1/4+f/4-s) ≤ -18/1000 := by
  dsimp
  rcases le_total 0 (1/4+(n-p)/4-s) with k|k
  · rw [max_eq_right k]
    repeat' first | apply And.intro | linarith
  · rw [max_eq_left k]
    repeat' first | apply And.intro | linarith

theorem six_high_exchange {x y z t u w m : ℝ}
    (hx : 1336/10000 ≤ x) (hy : x ≤ y) (hz : y ≤ z)
    (ht : z ≤ t) (hu : t ≤ u) (hw : u ≤ w) (hm : 52/100 ≤ m)
    (hl : 99999/100000 ≤ x+y+z+t+u+w) (ha : x+y+z+t+u+w ≤ 1)
    (hb : t+u+w-(x+y+z) ≤ 3*(2*m-1)-155/10000)
    (h₁ : y+t+w ≤ 1-m ∨ m ≤ y+t+w)
    (h₂ : x+t+w ≤ 1-m ∨ m ≤ x+t+w)
    (h₃ : x+z+w ≤ 1-m ∨ m ≤ x+z+w)
    (h₄ : x+y+w ≤ 1-m ∨ m ≤ x+y+w) :
    m ≤ x+y+w := by
  have h₅ : m ≤ y+t+w := by rcases h₁ with h|h <;> linarith
  have h₆ : m ≤ x+t+w := by rcases h₂ with h|h <;> linarith
  have h₇ : m ≤ x+z+w := by rcases h₃ with h|h <;> linarith
  rcases h₄ with h|h <;> linarith

theorem six_inner_shape {x y z t u w q : ℝ}
    (hx : x ≤ y) (hy : y ≤ z) (hz : z ≤ t) (ht : t ≤ u)
    (hl : 99999/100000 ≤ x+y+z+t+u+w)
    (hub : t+u+w ≤ q+2/10000) (hq : q ≤ 9/16)
    (hm : 52/100 ≤ x+y+w) (ha : x+y+z+t+u+w ≤ 1) :
    14576/100000 ≤ z ∧ z ≤ 16/100 ∧
    u ≤ 18848/100000 ∧ w ≤ 27118/100000 ∧ 5*(x+y+w) ≤ 2+3*w := by
  repeat' first | apply And.intro | linarith

theorem six_lower_direct {x y w p e : ℝ} (hx : x ≤ y)
    (hy : y ≤ 16/100) (he : e ≤ 1/16) (hq : p+e ≤ 9/16)
    (hn : 5*(x+y+w) ≤ 2+3*w) (hw : w ≤ (p+e)/2-626/10000) :
    3*(x+y+w)-p+e-1-y ≤ -2/10000 ∧ x+y+w ≤ 5312/10000 ∧
    x+y+w+e+3/2*(y+e)-1+7/192+2/3*(1/4-y-e) ≤ -17/1000 := by
  repeat' first | apply And.intro | linarith

theorem six_low_weight {v a b c : ℝ} (hn : 99999/100000 ≤ a+v)
    (ha : 1336/10000 ≤ a) (hu : a+b+c ≤ 5627/10000) :
    2*(b+c) ≤ v-819/100000 := by linarith

theorem six_high_weight {v a x w q : ℝ} (hn : a+v ≤ 1)
    (ha : 1336/10000 ≤ a) (hq : q ≤ 9/16) (hw : 1-q-2/10000 ≤ x+w) :
    v+82/10000 ≤ 2*(w+x) := by linarith

theorem six_only_four {v a b c : ℝ} (hn : 99999/100000 ≤ a+v)
    (ha : a ≤ 1/4) (hb : b ≤ 162/1000) (hc : c ≤ 162/1000) :
    2*(b+c) ≤ v-1/10 := by linarith

theorem six_collect_log {a b c d e w n : ℝ} (hn : n = a+b+c+d+e+w) :
    (n-a)+(n-b)+(n-c)+(n-d)+(n-e) = 4*n+w ∧
    (n-a)+(n-b)+(n-c)+(n-d)+(n-e)+(n-w) = 5*n := by
  constructor <;> linarith

theorem six_integer_window {x y z t u w : ℝ}
    (hx : 1336/10000 < x) (hy : 1336/10000 < y)
    (hz : 1336/10000 < z) (ht : 1336/10000 < t)
    (hu : 1336/10000 < u) (hn : x+y+z+t+u+w ≤ 1) :
    w < 332/1000 ∧ w < 3*(1336/10000) := by
  constructor <;> linarith

end GoldbachCollab.MajorBridge
