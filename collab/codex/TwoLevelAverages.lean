import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Note 300. Logarithms of the positive scales, including the variable old level. -/
namespace GoldbachCollab.MajorBridge

theorem twist_large_u {s r y u : ℝ} (hs : 0 ≤ s) (hr : r ≤ s) (hu : s/4 ≤ u) :
    s-3*u ≤ s/4 ∧ 2*s-y-2*u ≤ 2*s-y ∧
    r-2*u ≤ s/4+(r-3*s/4) ∧ s+r-y-u ≤ 2*s-y := by
  repeat' first | apply And.intro | linarith

theorem twist_largest_u {s u r : ℝ} (hs : 0 ≤ s) (hu : 3*s/8 ≤ u) :
    s-3*u ≤ 0 ∧ r-2*u ≤ r-3*s/4 := by
  exact ⟨by linarith, by linarith⟩

theorem twist_small_u {s u y r : ℝ} (hy : 7*s/4 ≤ y) (hys : y ≤ 2*s)
    (hu : u ≤ y/8) :
    7*s/32 ≤ y/8 ∧ u ≤ s/4 ∧ u+r-s ≤ r-3*s/4 := by
  repeat' first | apply And.intro | linarith

theorem twist_ramified {s u r d : ℝ}
    (hu : u ≤ 3*s/8) (hr : r ≤ s) (hd : s ≤ d) :
    r-d ≤ 0 ∧ r+2*u-s-(1-2*(7/64))*d ≤ -s/32 := by
  exact ⟨by linarith, by linarith⟩

theorem twist_norm {x y b₁ b₂ u r : ℝ} :
    (x-b₁-u)+(y-b₂-u)+u+r-(x+y+r) = -(b₁+b₂)-u := by linarith

theorem twist_level_ratios (s x y b u d o : ℝ) :
    let c := x+y+o-s-d
    let t := y-b-u
    t-c = s+d-x-b-u-o ∧ 2*t-c = s+d+y-x-2*b-2*u-o := by
  dsimp
  exact ⟨by linarith, by linarith⟩

theorem twist_maass_sixths {p d v : ℝ} (hd : 0 ≤ d) :
    -d+max (2*v) (-(p-d)/4+9*v)/3 ≤
    -11*d/12+max (2*v) (-p/4+9*v)/3 := by
  have hm : max (2*v) (-(p-d)/4+9*v) ≤ max (2*v) (-p/4+9*v)+d/4 := by
    apply max_le
    · linarith [le_max_left (2*v) (-p/4+9*v)]
    · linarith [le_max_right (2*v) (-p/4+9*v)]
  linarith

theorem twist_summable {s d b z u y : ℝ} (hu : u ≤ 3*s/8)
    (hy : 7*s/4 ≤ y) (hb : 0 ≤ b) (hbd : b ≤ d) (hd : d ≤ 2*s-z) :
    -11*d/12-d+2*(d-b)/3 ≤ -5*d/4 ∧
    -11*d/12-d+(s+b+u-y)+2*(d-b)/3 ≤ -53*d/48-3*z/16 := by
  exact ⟨by linarith, by linarith⟩

theorem twist_holder_balance {s y u r : ℝ} (hs : 0 ≤ s)
    (hy : 7*s/4 ≤ y) (hys : y ≤ 2*s) (hu : y/8 ≤ u) :
    max (-u) (r-s)+max 0 ((y-2*u)/3) ≤ y/8+max 0 (r-3*s/4) := by
  have hm : max (-u) (r-s) ≤ -y/8+max 0 (r-3*s/4) := by
    apply max_le
    · linarith [le_max_left 0 (r-3*s/4)]
    · linarith [le_max_right 0 (r-3*s/4)]
  have hn : max 0 ((y-2*u)/3) ≤ y/4 := max_le (by linarith) (by linarith)
  linarith

theorem twist_high_z {s y z : ℝ} (hz : s/32 ≤ z) (hs : 0 ≤ s) :
    max (2*s-y) (s/4)-z ≤ max (2*s-y) (y/8) := by
  have hm : 7*s/32 ≤ max (2*s-y) (y/8) := by
    linarith [le_max_left (2*s-y) (y/8), le_max_right (2*s-y) (y/8)]
  have h : max (2*s-y) (s/4) ≤ max (2*s-y) (y/8)+z :=
    max_le (by linarith [le_max_left (2*s-y) (y/8)]) (by linarith)
  linarith

theorem twist_low_z {s z p : ℝ} (hp : s ≤ p) (hz : z ≤ s/32) :
    -p/4+9*z/2 ≤ -7*s/64 := by linarith

theorem twist_return_to_t {s x t d : ℝ} (hx : x ≤ s) (hd : 0 ≤ d) :
    x+(t-d)-3*s+(s-x)+max (2*s-(t-d)) ((t-d)/8) ≤
    max 0 (9*t/8-2*s) ∧ 0 ≤ s-x := by
  have h : max (2*s-(t-d)) ((t-d)/8) ≤ max 0 (9*t/8-2*s) + 2*s-(t-d) := by
    apply max_le
    · linarith [le_max_left 0 (9*t/8-2*s)]
    · linarith [le_max_right 0 (9*t/8-2*s)]
  exact ⟨by linarith, by linarith⟩

end GoldbachCollab.MajorBridge
