import HalfDivisor

/-! Note 325. Fixed endpoints on the two four-factor regions. -/
noncomputable section
namespace GoldbachCollab.MajorBridge

theorem four_large_box {x y z w : ℝ}
    (hx : 0.1336 ≤ x) (hy : 0.2774 ≤ y) (hz : y ≤ z) (hw : z ≤ w)
    (ht : x+y+z+w ≤ 1) :
    x ≤ 0.1678 ∧ w ≤ 0.3116 ∧ w < y+z ∧ x+w ≤ 0.4452 ∧ 0.5548 ≤ y+z := by
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem four_large_coefficient {a b c : ℝ} :
    2*(a+b/6)+c/60 = 2*a+b/3+c/60 := by ring

theorem four_gap_small {p g B C : ℝ} (he : p+g ≤ 0.0625)
    (hg : g < B) (hp : C < p) (ht : B+0.0211 ≤ C) :
    g < 0.0207 := by linarith

theorem four_gap_pair {p r g : ℝ} (he : p+r+g ≤ 0.0625)
    (hp : 0.021 < p) (hr : 0.021 < r) : g < 0.0205 := by linarith

theorem four_gap_ends {ν π η : ℝ} (hn : ν ≤ π+η+0.00021) :
    let B := ν-π-0.0212
    let C := ν-π-0.0001
    B ≤ η-0.02099 ∧ B+0.0211 = C := by
  dsimp
  exact ⟨by linarith,by ring⟩

theorem four_long_integer {x w π η : ℝ}
    (hx : 0.1336 ≤ x) (hw : 0.3945 ≤ w) (hp : π ≤ 0.5) (he : η ≤ 0.0625)
    (hn : x+w ≤ π+η+0.00021) :
    let q := π+η
    let H := q-w
    let T := x+η
    0.5281 ≤ x+w ∧ x ≤ 0.16821 ∧ w ≤ 0.42911 ∧ T ≤ 0.23071 ∧
    1-x-w-q ≥ -0.12521 ∧ 1-x-w ≤ 0.4719 ∧ 1-w-q ≥ 0.00839 ∧
    H-T ≤ -0.0281 ∧ 2*H-π ≤ -0.164 ∧
    7/64+(1/4-T)+3*T+q-w-1 ≤ -0.0112 := by
  dsimp
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem four_long_pair {x p v w q : ℝ}
    (hx : 0.1336 ≤ x) (hp : 0.1336 ≤ p) (hv : p ≤ v) (hw : 0.3945 ≤ w)
    (hq : q ≤ 0.5625) (hn : x+w ≤ q+0.00021) (hs : p+v = w) :
    0.19725 ≤ v ∧ v ≤ 0.29551 ∧ 0.5281 ≤ x+p+v ∧
    0.57089 ≤ 1-w := by
  exact ⟨by linarith,by linarith,by linarith,by linarith⟩

theorem four_long_inner {q f v : ℝ}
    (hq : 0.529 ≤ q) (hq' : q ≤ 0.5625) (hf : 0 ≤ f) (hf' : f ≤ 0.0212)
    (hv : 0.19725 ≤ v) (hv' : v ≤ 0.2774) :
    let h := 2*q+f-1
    3*f+2*q-1-v ≤ -0.00865 ∧ 1.5*(q+f)-1 ≤ -0.1244 ∧
    0.058 ≤ h ∧ h ≤ 0.1462 ∧ 2*h-q ≤ -0.2701 ∧
    q+f+v/2-1+7/64+f+h/2 ≤ -0.0739 := by
  dsimp
  refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem four_split_windows {n p q : ℝ}
    (hp : 0.1336 ≤ p) (hn : n ≤ q+0.00021) (hq : q ≤ 0.5625) :
    1-(n-p) ≥ q+0.00839 := by linarith

theorem four_smooth_triple {a b c r s t : ℝ} :
    (a+r)*(b+s)*(c+t)-a*b*c =
      r*b*c+a*s*c+a*b*t+r*s*c+r*b*t+a*s*t+r*s*t := by ring

end GoldbachCollab.MajorBridge
end
