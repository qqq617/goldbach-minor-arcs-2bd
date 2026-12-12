import CrossedRightFactor

/-! Note 329. The crossed right divisor in the six-prime lower range. -/
noncomputable section
namespace GoldbachCollab.MajorBridge

variable {w y q ρ f h σ r α γ : ℝ}

def lowerCrossedData (w y q ρ f h σ r α γ : ℝ) : Prop :=
  0.5495 ≤ q ∧ q ≤ 0.5625 ∧ ρ ≤ 0.0625 ∧
  1.8*w+0.2 ≤ q+0.0629 ∧ q/2-0.0626 ≤ w ∧
  1+w-2*q-0.0003 ≤ 3*f ∧ f+q-ρ+3*y ≤ 1 ∧ f+q-ρ ≤ w+2*y ∧
  σ = y+ρ ∧ h = f+2*q-1 ∧ r = σ-h ∧ γ = f-α ∧
  α = max 0.012 (2*f+h-σ+0.0005)

def crossedAllowance (q ρ h α σ γ : ℝ) : ℝ :=
  2*q-ρ-2*h+α-σ-0.5-γ/2

theorem crossed_lower_identity (hz : 2*σ+ρ ≤ 0.5+γ/2) :
    2*(q+f-σ)-2*ρ-2*h-(2*f-α+σ)-max 0 (0.5+γ/2-2*σ-ρ) =
      crossedAllowance q ρ h α σ γ := by
  rw [max_eq_right (by linarith : 0 ≤ 0.5+γ/2-2*σ-ρ)]
  unfold crossedAllowance
  ring

theorem crossed_lower_source {x e p ξ : ℝ}
    (hq : 0.5495 ≤ q) (hQ : q ≤ 0.5625) (hp : q = p+e)
    (he : e ≤ 0.0625) (hi : 0 ≤ ξ) (hR : ρ = e-ξ)
    (hw : 1.8*w+0.2 ≤ q+e+0.0004) (hb : q/2-0.0626 ≤ w)
    (ha : x ≤ y) (hg : x+4*y+w ≤ 1)
    (hf : f = x+y+w-p-ξ) (hc : (1+w-2*q)/3-0.0001 ≤ f)
    (hs : σ = y+ρ) (hh : h = f+2*q-1) (hr : r = σ-h)
    (hu : γ = f-α) (hd : α = max 0.012 (2*f+h-σ+0.0005)) :
    lowerCrossedData w y q ρ f h σ r α γ ∧ x+w = q+f-σ ∧
    (1+w-2*q)/3 ≤ 1-q-3*w/2 ∧
    (1+w-2*q)/3 ≤ 4/5*(3/4-q-w/2) := by
  refine ⟨⟨hq,hQ,?_,?_,hb,?_,?_,?_,hs,hh,hr,hu,hd⟩,?_,?_,?_⟩ <;> linarith

set_option maxHeartbeats 1200000 in
theorem lower_crossed_range (hD : lowerCrossedData w y q ρ f h σ r α γ) :
    0.148 ≤ y ∧
    y ≤ 0.159 ∧
    0.055 ≤ ρ ∧
    0.209 ≤ σ ∧
    σ ≤ 0.221 ∧
    0.136 ≤ h ∧
    h ≤ 0.167 ∧
    0.048 ≤ r ∧
    r ≤ 0.085 ∧
    f ≤ 0.051 := by
  rcases hD with ⟨_,_,_,_,_,_,_,_,_,_,_,_,ha⟩
  clear ha
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_,?_,?_⟩
  all_goals linarith

set_option maxHeartbeats 1200000 in
theorem lower_crossed_split (hD : lowerCrossedData w y q ρ f h σ r α γ) :
    0.012 ≤ α ∧
    α ≤ 0.036 ∧
    0.006 ≤ γ ∧
    γ ≤ 0.032 ∧
    2*f+h-α-σ ≤ -0.0005 ∧
    2*σ+ρ ≤ 0.5+γ/2 ∧
    1.5*(q+f)-1+α ≤ -0.05 ∧
    2*h+f-α-q ≤ -0.18 := by
  rcases hD with ⟨_,_,_,_,_,_,_,_,_,_,_,_,ha⟩
  rw [max_def] at ha
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_⟩
  all_goals split at ha <;> linarith

set_option maxHeartbeats 1200000 in
theorem lower_crossed_main (hD : lowerCrossedData w y q ρ f h σ r α γ) :
    let C := crossedAllowance q ρ h α σ γ
    let T := α+h-ρ
    α ≤ C-0.01 ∧
    3*α-ρ ≤ C-0.0017 ∧
    T-2*ρ+max 0 (h-y) ≤ C-0.017 ∧
    T+h-ρ+2*(f-y) ≤ C-0.023 := by
  rcases hD with ⟨_,_,_,_,_,_,_,_,_,_,_,_,ha⟩
  rw [max_def] at ha
  dsimp [crossedAllowance]
  refine ⟨?_,?_,?_,?_⟩
  all_goals split at ha <;> first | linarith | (rw [max_def]; split <;> linarith)

set_option maxHeartbeats 1200000 in
theorem lower_crossed_mean (hD : lowerCrossedData w y q ρ f h σ r α γ) :
    let C := crossedAllowance q ρ h α σ γ
    let T := α+h-ρ
    crossedInterpolation T (2*α+r-h) γ ≤ C-0.034 ∧
    crossedInterpolation T (3*α+r-y) γ ≤ C-0.0088 := by
  rcases hD with ⟨_,_,_,_,_,_,_,_,_,_,_,_,ha⟩
  rw [max_def] at ha
  dsimp [crossedAllowance,crossedInterpolation]
  refine ⟨?_,?_⟩
  all_goals rw [max_def]; split at ha <;> split <;> linarith

set_option maxHeartbeats 1200000 in
theorem lower_crossed_unit (hD : lowerCrossedData w y q ρ f h σ r α γ) :
    let C := crossedAllowance q ρ h α σ γ
    let T := α+h-ρ
    α+r-2*ρ+7/64*max 0 (T-(α+r-2*ρ)) ≤ C-0.05 := by
  rcases hD with ⟨_,_,_,_,_,_,_,_,_,_,_,_,ha⟩
  rw [max_def] at ha
  dsimp [crossedAllowance]
  rw [max_def]; split at ha <;> split <;> linarith

set_option maxHeartbeats 1200000 in
theorem lower_crossed_pair (hD : lowerCrossedData w y q ρ f h σ r α γ) (hf : f ≤ 0.03135) :
    let C := crossedAllowance q ρ h α σ γ
    let T := α+h-ρ
    α ≤ 0.0295 ∧
    γ ≤ 0.0295 ∧
    α+r-0.061+7/64*max 0 (T-(α+r-0.061)) ≤ C-0.0098 := by
  rcases hD with ⟨_,_,_,_,_,_,_,_,_,_,_,_,ha⟩
  rw [max_def] at ha
  dsimp [crossedAllowance]
  refine ⟨?_,?_,?_⟩
  all_goals split at ha <;> first | linarith | (rw [max_def]; split <;> linarith)

end GoldbachCollab.MajorBridge
end
