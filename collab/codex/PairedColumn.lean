import ProgressionLevel

/-! Note 317. Frequency multiplicity and exact exponent estimates. -/
noncomputable section
namespace GoldbachCollab.MajorBridge

theorem paired_frequency_unique {t s h k v w : ℤ} (hc : IsCoprime s t)
    (he : h*t-k*s=v*t-w*s) : s ∣ h-v := by
  obtain ⟨i,j,hij⟩ := hc
  exact ⟨(h-v)*i+(k-w)*j, by linear_combination j*he - (h-v)*hij⟩

theorem paired_regular_frequency {a t s d r v z y x m : ℤ}
    (he : x*t = r*v + s*z) (hu : x*(a*t*d)*m=1+s*y) :
    (a*d*r*v)*m ≡ 1 [ZMOD s] := by
  rw [Int.modEq_iff_dvd]
  exact ⟨a*d*m*z-y, by linear_combination a*d*m*he - hu⟩

theorem paired_frequency_reduced {a H J T q β U : ℝ}
    (h : J*T=U*q*β) (h' : U=a*H) :
    J*T+q=q*(1+a*H*β) := by
  rw [h, h']
  ring

theorem paired_old_interpolation {r h x y : ℝ} (he : r+h=x+y) :
    (1-7/64)*(r-x)+(7/64)*h=(1-2*(7/64))*(r-x)+(7/64)*y := by
  linear_combination (7/64)*he

theorem paired_weight_cost {D V H G U : ℝ} (h : U ≤ V) (h' : U ≤ G) :
    2*(7/64)*D + (13/32)*(H-2*D-2*V) + (19/32)*(D+V-H+U)
      ≤ 3/8*G-3/16*H := by
  linarith

theorem paired_first_cost {D V H G U : ℝ} (h : U ≤ V) (h' : U ≤ G)
    (hd : D+V ≤ H) :
    2*(7/64)*D+U-H ≤ (1-2*(7/64))*(G-H) := by
  linarith

theorem paired_old_saving {r h x y f : ℝ} (hx : 0.1336 ≤ x) (hy : x ≤ y)
    (hf : f ≤ 0.03662) (hr : r ≤ x+0.0002) (he : r+h=x+y) :
    0.5+f/2-2*(x+y)+(1-7/64)*(r-x)+(7/64)*h ≤ -0.00132 := by
  linarith

theorem paired_extra_saving {σ f h r x : ℝ} (hs : σ ≤ 0.28135)
    (hf : f ≤ 0.03662) (hr : r ≤ x+0.0002)
    (hd : 0.1008 ≤ h-f) :
    0.26*σ+(25/32)*(f-h) ≤ -0.005599 ∧
    (19/32)*(0.002*σ+r-x)+3/8*f-3/16*h ≤ -0.010 :=
  ⟨by linarith, by linarith⟩

theorem paired_support {σ f h r x : ℝ} (hs : σ ≤ 0.28135) (hp : 0.1336 ≤ x)
    (hσ : 2*x ≤ σ) (he : r+h=σ) (hr : r ≤ x+0.0002) (hf : f ≤ 0.03662)
    (hh : h ≤ 0.1618) :
    0.47*σ ≤ x ∧ 0.36*σ ≤ r ∧ r ≤ 0.502*σ ∧ r ≤ 0.002*σ+x ∧
    0.5+f/2-2*σ ≤ -0.016 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> linarith

theorem paired_short_cost {σ h r : ℝ} (hs : σ ≤ 0.28135) (hl : 0.2672 ≤ σ)
    (hh : 0.1333 ≤ h) (hu : h ≤ 0.1618) (he : r+h=σ) :
    (7/32)*(σ+h)-h ≤ -0.036 ∧ (7/32)*σ-(1-7/32)*r ≤ -0.020 :=
  ⟨by linarith, by linarith⟩

end GoldbachCollab.MajorBridge
end
