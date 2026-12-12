import PairedColumn

/-! Note 318. Sorted real scales, auxiliary congruences and margins. -/
noncomputable section
namespace GoldbachCollab.MajorBridge

theorem upper_scales {x y z t u w q : ℝ}
    (hx : 0.1336 ≤ x) (hy : x ≤ y) (hz : y ≤ z) (ht : z ≤ t) (hu : t ≤ u)
    (he : x+y+z+t+u+w = 1) (_hl : 0.5504 ≤ q) (hq : q ≤ 0.5625)
    (hw : x+w ≥ 1-q-0.0002) (hm : 2*q+6*x+7/96 ≥ 2-0.0003) :
    0.2672 ≤ x+y ∧ x+y ≤ 0.28135 ∧ w+x+y ≤ 0.5992 ∧
    0.0084 ≤ w+x+y-q ∧ w+x+y-q ≤ 0.03662 ∧
    0.1334 ≤ w+x+y+q-1 ∧ w+x+y+q-1 ≤ 0.1617 ∧
    0.1008 ≤ w+x+y+q-1-(w+x+y-q) ∧ 1-w-q ≤ x+0.0002 := by
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem upper_sorted_gain {x y z t u w q κ : ℝ}
    (hy : x ≤ y) (hz : y ≤ z) (ht : z ≤ t) (hu : t ≤ u)
    (he : x+y+z+t+u+w ≤ 1) :
    (w+x+y-q)+(w+x+y+q-1)+(x+y)/2-w-κ/2 ≤ -κ/2 := by
  linarith

theorem upper_class_separate {c d s t a g δ : ℤ}
    (ha : IsCoprime d a) (hg : IsCoprime a g)
    (h₁ : a ∣ d*s-c) (h₂ : a ∣ d*t-c)
    (h₃ : g*δ ∣ s-t) : a*g ∣ s-t := by
  obtain ⟨i,j,hij⟩ := ha
  obtain ⟨k,l,hkl⟩ := hg
  obtain ⟨u,hu⟩ := h₁
  obtain ⟨v,hv⟩ := h₂
  obtain ⟨b,hb⟩ := h₃
  have h₄ : s-t=a*(i*(u-v)+j*(s-t)) := by
    linear_combination i*hu-i*hv-(s-t)*hij
  exact ⟨k*δ*b+l*(i*(u-v)+j*(s-t)), by
    linear_combination k*a*hb + l*g*h₄ - (s-t)*hkl⟩

theorem upper_pooled_phase {a c s t d y i : ℤ}
    (j : ℤ) (hd : d ≡ a*y [ZMOD c]) (hi : i*(d*s*t) ≡ 1 [ZMOD c]) :
    (a*i)*(y*s*t) ≡ 1 [ZMOD c] ∧
    (a*i)*(j*y*s*t) ≡ j [ZMOD c] := by
  rw [Int.modEq_iff_dvd] at hd hi
  obtain ⟨u,hu⟩ := hd
  obtain ⟨v,hv⟩ := hi
  constructor
  · rw [Int.modEq_iff_dvd]
    exact ⟨v-i*u*s*t, by linear_combination hv - i*s*t*hu⟩
  · rw [Int.modEq_iff_dvd]
    exact ⟨j*(v-i*u*s*t), by linear_combination j*hv - j*i*s*t*hu⟩

theorem upper_ap_size {D S N : ℝ} (h : N=D*S) (a : ℝ) :
    N^4 = N*D*(D^2*S^3) ∧
    N^2 * (S^2*a) = D^2*S^4*a := by
  rw [h]
  constructor <;> ring

theorem upper_spectral_ratio {D S F H G a b : ℝ} (he : F=a*G)
    (hb : b^2=a) (r : ℝ) :
    S^2*(D*S)*(b*r)*H*G*b = F*H*r*(D*S^3) := by
  rw [he, ← hb]
  ring

theorem upper_diagonal {f h σ : ℝ} (hf : f ≤ 0.03662)
    (hh : h ≤ 0.1618) (hs : 0.2672 ≤ σ) :
    2*f+h-σ ≤ -0.03216 ∧ 7/64+f+h/2-σ ≤ -0.040305 := by
  constructor <;> linarith

theorem upper_shared {x h : ℝ} (hx : 0.1336 ≤ x) (hh : h ≤ 0.1618) :
    7/64 + (h-x)/2 - x ≤ -0.010125 ∧ 7/64 - x ≤ -0.010125 := by
  constructor <;> linarith

end GoldbachCollab.MajorBridge
end
