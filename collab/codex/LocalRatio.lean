import DeterminantSwap

/-! Identities at the shared primes and the scale comparison in 357–359. -/
noncomputable section
namespace GoldbachCollab.MajorBridge

theorem ratio_normalizer (a b c d B x : ℤ) :
    B*x*a+c-(B*x*b+d)*(B*x)=c+B*x*(a-d)-B^2*x^2*b := by ring

theorem ratio_hecke_weights (a d r : ℝ) :
    (a*r)*d^2=d*r*(a*d) := by ring

theorem ratio_determinant {R S P m i G K T b v z : ℤ}
    (hr : R=P*T+G*i*z) (hs : S=G*v-b*P)
    (hd : R*S-G^2*i*K=P*m) :
    P*(T*S-m-b*G*i*z)=G^2*i*(K-z*v) := by
  linear_combination hd-S*hr-G*i*z*hs

theorem ratio_partial {R S P m i G T b z g u : ℤ}
    (hr : R=P*T+G*i*z) (hs : T*S=m+b*G*i*z+g*G*i*u) :
    T*(R*S-P*m)=G*i*z*(m+b*R)+R*g*G*i*u := by
  linear_combination R*hs+m*hr

theorem ratio_partial_phase {R S P m i G T b z g u n k x y : ℤ}
    (hr : R=P*T+G*i*z) (hs : T*S=m+b*G*i*z+g*G*i*u)
    (hn : n-k*R=G*x) (hm : m+b*R=G*y) :
    (n-k*R)*T*(R*S-P*m)=G^3*i*z*x*y+R*g*G^2*i*u*x := by
  rw [hn, mul_assoc, ratio_partial hr hs, hm]
  ring

theorem ratio_full_phase {R S P m i G T b z g u n k l : ℤ}
    (hr : R=P*T+G*i*z) (hs : T*S=m+b*G*i*z+g*G*i*u) :
    T*(l*R+(n-k*R)*S+k*P*m)-(l*P*T^2+n*m) =
      G*i*z*(l*T+b*n-k*(b*P*T+m)-k*b*G*i*z)+(n-k*R)*g*G*i*u := by
  rw [hr]
  linear_combination (n-k*(P*T+G*i*z))*hs

theorem ratio_change_lift {R i G P T z t u : ℤ}
    (hr : R=P*T+G*i*z) (hu : G*i*t=u) :
    R+P*u=P*(T+u)+G*i*z ∧
    R=P*(T+u)+G*i*(z-P*t) := by
  rw [hr, ← hu]
  constructor <;> ring

theorem ratio_product_class (A B P P₀ P₁ k : ℤ) (hp : P=P₀*P₁) :
    (-k*B*P)*P₀*(A*P₁)^2=(k*A*P)*(-A*B*P)*P₁ := by
  rw [hp]
  ring

theorem ratio_scale (G h i : ℤ) :
    G^3*h*i=(h*G)*G^2*i := by ring

theorem ratio_zero {r s u v c t i k : ℤ}
    (hr : r=u+t*c) (hs : s=v-t*c) (hd : r*s=i*k) :
    u*v-i*k=t*c*(r-s-t*c) := by
  rw [← hd, hr, hs]
  ring

theorem ratio_zero_phase (D b d a l z : ℤ) :
    b*(l*D*b*a)-l*D*d*(d*a)*z^2=l*D*a*(b-d*z)*(b+d*z) := by ring

theorem ratio_sieve (u t : ℝ) (ht : 0 ≤ t) :
    max 0 (u+t)-t ≤ max 0 u := by
  have hl := le_max_left (0:ℝ) u
  have hr := le_max_right (0:ℝ) u
  rcases max_choice 0 (u+t) with h|h <;> rw [h] <;> linarith

theorem ratio_cost {d b h v z m n j M N J w u : ℝ}
    (hd : 0 ≤ d) (hb : 0 ≤ b) (hh : 0 ≤ h) (hz : 0 ≤ z)
    (hu : 0 ≤ u) (hl : h+v+z+u ≤ 2)
    (hw : 0 ≤ w) (hw' : w ≤ 1) (hv : w ≤ v)
    (hm : w ≤ m) (hn : w ≤ n) (hj : w ≤ j)
    (hm' : m ≤ M) (hn' : n ≤ N) (hj' : j ≤ J)
    (hM : M ≤ 2) (hN : N ≤ 2) (hJ : J=2+d-b) (hs : M+N+J ≤ 6+2*d-h) :
    -4-2*d+h-v-(1-7/32)*z+2*w+max 0 (v-1)+max 0 (j+v-4+u)-u+
      detBlock m M+detBlock n N+detBlock j J ≤ 0 := by
  have hc := det_swap_cost hd hb hh hz (show h+v+z ≤ 2 by linarith)
    hw hw' hv hm hn hj hm' hn' hj' hM hN hJ hs
  unfold detCost at hc
  linarith [ratio_sieve (j+v-4) u hu]

theorem ratio_single_axis {y g x q : ℝ}
    (hy : y ≤ 2*g) (hx : q+y ≤ 2*x) :
    y-x ≤ g-q/2 ∧ y-g-x ≤ -q/2 := by
  constructor <;> linarith

theorem ratio_effective_range {g q : ℝ} (hg : 192*g ≤ 25*q) :
    3*g+(7/64-1/2)*q ≤ 0 := by linarith

theorem ratio_lift {x d h g r q : ℝ} (hx : x ≤ g+q/2)
    (hr : r ≤ d+h) : x-d-h ≤ g-r+q/2 := by linarith

end GoldbachCollab.MajorBridge
end
