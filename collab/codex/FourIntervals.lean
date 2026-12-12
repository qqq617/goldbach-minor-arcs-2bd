import TruncatedInverse

/-! Note 322. Choice of intervals for the four-prime term. -/
noncomputable section
open Finset ArithmeticFunction
namespace GoldbachCollab.MajorBridge

theorem outer_pair_geometry {x y z w : ℝ}
    (hx : 0.1336 ≤ x) (hy : x ≤ y) (hz : y ≤ z)
    (hw : w ≤ y+z) (ht : x+y+z+w ≤ 1) :
    x+w ≤ 0.6 ∧ 2*(x+w)-x ≤ 1 ∧ (x+w)+2*x ≤ 1 ∧ w ≤ 0.4332 := by
  exact ⟨by linarith, by linarith, by linarith, by linarith⟩

theorem middle_pair_geometry {x y z w : ℝ}
    (hx : 0.1336 ≤ x) (hy : x ≤ y) (hz : y ≤ z)
    (hw : z ≤ w) (ht : x+y+z+w ≤ 1) :
    y+z ≤ 0.5776 ∧ 2*(y+z)-y ≤ 1 ∧ z ≤ 0.3664 := by
  exact ⟨by linarith, by linarith, by linarith⟩

theorem upper_pair_corner {x y z w : ℝ}
    (hx : 0.1336 ≤ x) (_hy : 0.281 ≤ y) (hz : y ≤ z)
    (hw : z ≤ w) (ht : x+y+z+w ≤ 1) (hm : 0.5705 ≤ y+z) :
    x ≤ 0.14425 ∧ w ≤ 0.2959 ∧ x+w ≤ 0.4295 := by
  exact ⟨by linarith, by linarith, by linarith⟩

theorem upper_four_aux {ν s q : ℝ}
    (hq : 0.529 ≤ q) (hq' : q ≤ 0.5625) (_hn : q+0.0002 ≤ ν)
    (hn' : ν ≤ 0.6) (hs : 0.1336 ≤ s) (hs' : s ≤ 0.205)
    (hd : 2*ν-s ≤ 1) (_hd' : ν-s ≤ 0.4332) :
    let h := ν+q-1
    let f := ν-q
    f ≤ 0.071 ∧ h-s ≤ -0.0043 ∧ f+h/2-s ≤ -0.047 ∧
    7/64-1+(ν+q)/2+3/2*(s+0.0001) ≤ -0.0017 ∧
    7/64-1/2+3/2*(s+0.0001)+7/64*(h+s+0.0001) ≤ -0.042 := by
  dsimp
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem upper_outer_aux {ν s q : ℝ}
    (hq : 0.529 ≤ q) (hq' : q ≤ 0.5625) (_hn : q+0.0002 ≤ ν)
    (hn' : ν+2*s ≤ 1) (hs : 0.205 ≤ s) (hs' : s ≤ 0.215) :
    let h := ν+q-1
    let f := ν-q
    f ≤ 0.061 ∧ h-s ≤ -0.0525 ∧ f+h/2-s ≤ -0.08 ∧
    7/64-1+(ν+q)/2+3/2*(s+0.0001) ≤ -0.0017 ∧
    7/64-1/2+3/2*(s+0.0001)+7/64*(h+s+0.0001) ≤ -0.027 := by
  dsimp
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem upper_four_plain {ν s q : ℝ}
    (hq : 0.529 ≤ q) (hn : ν ≤ 0.5776)
    (hs : 0.205 ≤ s) (hs' : s ≤ 0.245) :
    3*ν-q-1-s ≤ -0.0012 ∧
    ν+3/2*s-1+7/192+2/3*(1/4-s) ≤ -0.0027 := by
  exact ⟨by linarith, by linarith⟩

theorem upper_four_inner {ν s q : ℝ}
    (hq : 0.529 ≤ q) (hq' : q ≤ 0.5625)
    (hn : ν ≤ 0.5776) (hs : 0.245 ≤ s) (_hs' : s ≤ 0.28525) :
    let h := ν+q-1
    let f := ν-q
    f ≤ 0.0486 ∧ h ≤ 0.1401 ∧ 2*f+h-s ≤ -0.0412 ∧
    7/64+f+h/2-s ≤ -0.016 ∧ 2*h-q ≤ -0.28 := by
  dsimp
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

def fourSpectrum (v s q : ℝ) : ℝ :=
  let h := v+q-1
  v+3/2*s-1+max 0 (1/4+(v-q)/4-s) +
      max 0 ((10*s-27*h+40*max 0 (s/4-h))/134)

set_option maxHeartbeats 1600000 in
theorem four_spectrum_bound {v s q : ℝ}
    (hs : s ≤ 0.281 ∧ v ≤ 0.5776 ∧ 0.529 ≤ q ∨
          s ≤ 0.28525 ∧ v ≤ 0.5705 ∧ 0.529 ≤ q ∨
          s ≤ 0.271 ∧ v ≤ q+0.0307 ∧ q ≤ 0.5625 ∨
          s ≤ 0.2774 ∧ v ≤ q+0.0212 ∧ q ≤ 0.5625 ∨
          s ≤ 0.28135 ∧ v ≤ q+0.0152 ∧ q ≤ 0.5625) :
    fourSpectrum v s q ≤ -0.0002 := by
  unfold fourSpectrum
  dsimp
  rcases hs with ⟨hs,hv,hq⟩|⟨hs,hv,hq⟩|⟨hs,hv,hq⟩|⟨hs,hv,hq⟩|⟨hs,hv,hq⟩ <;>
    rw [max_def, max_def, max_def] <;> split_ifs <;> linarith

theorem lower_four_divisor {ν π q η ζ ξ : ℝ}
    (hq : q = π+η) (hn : ν ≤ q+0.0002)
    (hz : 0.0025 ≤ ζ) (_hB : 0 < ν-π-ζ-0.0002)
    (h₁ : ν-π-ζ-0.0002 ≤ ξ) (h₂ : ξ < ν-π-0.0002) :
    ν-π-ζ-0.0002 ≤ η-0.0025 ∧ 0.0002 < ν-π-ξ ∧ ν-π-ξ ≤ ζ+0.0002 := by
  exact ⟨by linarith, by linarith, by linarith⟩

theorem lower_four_plain {v q τ : ℝ}
    (hq : q ≤ 0.5625) (hv : v ≤ q+0.0212) (ht : τ ≤ 0.2515) :
    v+3/2*τ-1+7/192+2/3*max 0 (1/4-τ) ≤ -0.0025 := by
  rw [max_def]
  split <;> linarith

theorem lower_four_diag {f q s : ℝ} (hq : q ≤ 0.5625)
    (h : f ≤ 0.0307 ∧ 0.2175 ≤ s ∨ f ≤ 0.0212 ∧ 0.189 ≤ s ∨
      f ≤ 0.0152 ∧ 0.171 ≤ s ∨ f ≤ 0.0027 ∧ 0.1336 ≤ s) :
    3*f+2*q-1-s ≤ -0.0004 := by
  rcases h with h|h|h|h <;> obtain ⟨h₁,h₂⟩ := h <;> linarith

theorem lower_four_join {ν q ρ s f : ℝ}
    (hq : q ≤ 0.5625) (hr : ρ ≤ 0.0625) (hv : ν+ρ = q+f)
    (h : f ≤ 0.0212 ∧ s ≤ 0.189 ∧ ν-s ≤ 0.3945 ∨
         f ≤ 0.0152 ∧ s ≤ 0.171 ∧ ν-s ≤ 0.4065) :
    3*f+2*q-1-(s+ρ) ≤ -0.0006 ∧ s+ρ ≤ 0.2515 := by
  rcases h with ⟨h₁,h₂,h₃⟩|⟨h₁,h₂,h₃⟩ <;> constructor <;> linarith

theorem lower_four_inner {q f s : ℝ}
    (hq : 0.529 ≤ q) (hq' : q ≤ 0.5625) (hf : 0 ≤ f) (hf' : f ≤ 0.0307)
    (hs : 0.2175 ≤ s) (hs' : s ≤ 0.28135) :
    let h := 2*q+f-1
    0.058 ≤ h ∧ h ≤ 0.1557 ∧ f+h-s ≤ -0.031 ∧
    3/2*(q+f)-1 ≤ -0.11 ∧ 2*h-q ≤ -0.25 ∧
    q+f+3/2*s-1+7/64+f+h/2-s ≤ -0.047 := by
  dsimp
  refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> linarith

end GoldbachCollab.MajorBridge
end
