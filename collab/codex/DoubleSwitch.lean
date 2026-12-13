import DualFrequencies

/-! Arithmetic identities and log-scale comparisons for 364–368. -/
noncomputable section
namespace GoldbachCollab.MajorBridge

theorem switch_spectral_gain {v v' z : ℝ}
    (hv : 2*v ≤ z) (hv' : 2*v' ≤ z) :
    3*v'-2*z ≤ -v ∧ v'-z ≤ -v := by
  constructor <;> linarith

theorem switch_additive_crt {b x y k q : ℤ} (h : b=x*q+y*k) :
    b-x*q=y*k := by rw [h]; ring

theorem switch_common_lcm {v q k l r s : ℕ}
    (hr : q*k ∣ v*r) (hs : q*l ∣ v*s) :
    q*Nat.lcm k l ∣ v*Nat.lcm r s := by
  rw [← Nat.lcm_mul_left]
  apply Nat.lcm_dvd
  · exact hr.trans (Nat.mul_dvd_mul_left v (Nat.dvd_lcm_left r s))
  · exact hs.trans (Nat.mul_dvd_mul_left v (Nat.dvd_lcm_right r s))

theorem switch_frequency_count {m b q r t M v w c : ℝ}
    (ht : t ≤ w) (hr : b+c ≤ v) (hm : m ≤ M+b+c-w-r) :
    m+(q+r)+t-q ≤ M+v := by linarith

theorem switch_frequency_norm {m b q r t M v w c B R : ℝ}
    (ht : t ≤ w) (hr : b+c ≤ v) (hm : m ≤ M+b+c-w-r)
    (hh : c ≤ r) (hB : 0 ≤ B) (hM : B+M ≤ R) :
    (q+r)+(w+m-R)+(m+t-q)+B ≤ b+v+R := by
  have hg := switch_frequency_count (q := q) ht hr hm
  linarith

theorem switch_frequency_length {x r m b W R e n u C z I : ℝ}
    (hm : W+m ≤ R+b) (he : e ≤ 0) (ht : e+n ≤ 2*x+C+2*z-I-u) :
    u+W+m-R+e+max n (x+r-u) ≤ b+max (x+r) (2*x+C+2*z-I) := by
  have h₁ := le_max_left (x+r) (2*x+C+2*z-I)
  have h₂ := le_max_right (x+r) (2*x+C+2*z-I)
  rcases max_choice n (x+r-u) with h|h <;> linarith

theorem switch_first_pole (d t u v : ℕ) (hd : d=u*v) (ht : u ∣ t) (hv : 0 < t) :
    d*v ≤ t*v^2 := by
  rw [hd, mul_assoc, ← pow_two]
  exact Nat.mul_le_mul_right _ (Nat.le_of_dvd hv ht)

theorem switch_long {x v r I Q : ℝ} (hx : x=v+r) (hi : v+Q ≤ I) :
    2*x+Q-I ≤ x+r := by linarith

theorem switch_short {x v r I J Q : ℝ} (hx : x=v+r)
    (hj : J ≤ v+Q) (hs : J ≤ I) :
    x+r+J-Q ≤ 2*x ∧ 2*x+J-I ≤ 2*x := by constructor <;> linarith

theorem switch_mixed_pole {z I J w f d D h a e T t : ℝ} (hh : I+w+f ≤ T-h-a)
    (hj : J=t-h-e-a) (hd : 2*d+e ≤ D) :
    z+w+I+f-D-2*h-2*a+2*d+2*z-J ≤ 3*z+T-t-2*h-2*a := by linarith

theorem switch_new_level {C P L E s d n : ℤ}
    (hp : P=d*C) (hl : n*E=d*L) (hs : s*E*n=P)
    (hd : d ≠ 0) : C=L*s := by
  apply mul_left_cancel₀ hd
  linear_combination -hp+s*hl-hs

theorem switch_phase {x y D E s L k : ℤ}
    (hx : x*(E*s) ≡ D [ZMOD k]) (hy : E*y ≡ 1 [ZMOD k]) :
    x*(s*L) ≡ D*y*L [ZMOD k] := by
  have h := (hx.mul_right y).mul_right L
  have g := hy.mul_left (x*s*L)
  have j : x*(E*s)*y*L=x*s*L*(E*y) := by ring
  rw [j] at h
  simpa [mul_assoc] using g.symm.trans h

theorem switch_matrix {a b c d W k l : ℤ} (h : a*d*W-b*c=1) :
    c*(-k*b+l*a*W)-k=W*a*(c*l-k*d) := by
  linear_combination k*h

theorem switch_lift {v L Y s a : ℝ} (h : 2*s+2*a ≤ v+L+Y) :
    2*s+2*a-v-L ≤ Y := by linarith

theorem switch_both_levels {r R u b a v L Y d g x T z : ℝ}
    (hr : r ≤ 6/17) (hu : u ≤ 4/17) (hg : 0 ≤ g) (hb : 0 ≤ b)
    (hd : g+b ≤ d) (hx : x=a+r) (ht : T ≤ a+3*r+u+b-d+z)
    (hR : r ≤ R) (hh : R ≤ 1/2)
    (hL : 2+2*a ≤ v+L+Y) (hY : 2+2*a+2*d-b-g-2*r ≤ Y) :
    2*x+2*T-v-L-2*Y ≤ 2*z ∧ 2*x+2*R-v-L-Y ≤ 0 ∧
      x+T-v-L-Y ≤ z ∧ 2*T-2*R-v-L-Y ≤ 2*z := by
  have h := dual_small_common hr hu
  repeat' apply And.intro
  all_goals linarith

end GoldbachCollab.MajorBridge
end
