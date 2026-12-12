import Mathlib.Data.Int.Interval
import Mathlib.Algebra.GCDMonoid.Basic
import Mathlib.RingTheory.Coprime.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.GCongr

/-! The frequency count and power savings used in 003 and 004. -/

namespace GoldbachCollab.Moments.LongFactor

/-- The first coordinate has one residue class modulo the reduced step. -/
theorem step_dvd {a b c : ℤ} (h : IsCoprime b a)
    {x y : ℤ × ℤ} (hx : x.1*a - x.2*b = c) (hy : y.1*a - y.2*b = c) :
    b ∣ x.1 - y.1 := by
  apply h.dvd_of_dvd_mul_right
  exact ⟨x.2-y.2, by linarith⟩

/-- For t₁ = gb, t₂ = ga, count all distinct pairs on the line at k = gc.
The second coordinate need not be restricted. -/
theorem line_card (s : Finset (ℤ × ℤ)) {H a b c : ℤ} (hH : 0 ≤ H)
    (hb : 0 < b) (hco : IsCoprime b a)
    (hs : ∀ x ∈ s, -H ≤ x.1 ∧ x.1 ≤ H ∧ x.1*a - x.2*b = c) :
    (s.card : ℤ) * b ≤ 2*H + b := by
  have hcard : s.card ≤ (Finset.Icc (0:ℤ) (2*H/b)).card := by
    refine Finset.card_le_card_of_injOn (fun x : ℤ × ℤ => (x.1+H)/b) ?_ ?_
    · intro x hx
      obtain ⟨hl,hu,_⟩ := hs x hx
      exact Finset.mem_Icc.mpr
        ⟨Int.ediv_nonneg (by linarith) hb.le, Int.ediv_le_ediv hb (by linarith)⟩
    · intro x hx y hy hxy
      have tx := (hs x hx).2.2
      have ty := (hs y hy).2.2
      have hr : (x.1+H)%b = (y.1+H)%b := by
        apply Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
        rw [show x.1+H-(y.1+H) = x.1-y.1 by ring]
        exact Int.emod_eq_zero_of_dvd (step_dvd hco tx ty)
      change (x.1+H)/b = (y.1+H)/b at hxy
      have hh := Int.emod_add_mul_ediv (x.1+H) b
      rw [hr,hxy,Int.emod_add_mul_ediv] at hh
      have he : x.1 = y.1 := by linarith
      refine Prod.ext he (Int.eq_of_mul_eq_mul_right hb.ne' ?_)
      rw [he] at tx
      linarith
  rw [Int.card_Icc] at hcard
  have hs' := Int.ofNat_le.mpr hcard
  have hd : 0 ≤ 2*H/b := Int.ediv_nonneg (by linarith) hb.le
  rw [Int.toNat_of_nonneg (by omega)] at hs'
  have hc := mul_le_mul_of_nonneg_right hs' hb.le
  linarith [Int.ediv_mul_le (2*H) hb.ne']

theorem square_count {m x : ℝ} (hm : 0 ≤ m) (h : m ≤ 1+x) :
    m^2 ≤ 2*m + x^2 := by
  nlinarith [mul_le_mul_of_nonneg_left h hm, sq_nonneg (m-x)]

theorem six_only {a v : ℝ} (ha : 127/1000 < a) (hv : a+v ≤ 1) :
    v < 7*(127/1000) := by linarith

/-- Both choices for the Poisson variable in 004 (9). -/
theorem shorter_dual (n j d w : ℝ) :
    min (2*n+d-w) (2*j+w-d) = n+j-|n+d-(j+w)| := by
  rcases le_total (n+d) (j+w) with h|h
  · rw [min_eq_left (by linarith), abs_of_nonpos (by linarith)]
    ring
  · rw [min_eq_right (by linarith), abs_of_nonneg (by linarith)]
    ring

theorem sqrt_factor (n j d w : ℝ) :
    2*w + 2*j + (2*n+d-w) = 2*(n+j)+d+w ∧
    2*d + 2*n + (2*j+w-d) = 2*(n+j)+d+w := by
  constructor <;> ring

theorem normalized (n j w y : ℝ) :
    let t := n+j
    let d := 1-n-y
    let h := j+w-y
    2*t + 2*h - d - w = 3*t + (j+w) - y - 1 := by
  dsimp
  ring

theorem plain {n w y δ : ℝ} (hn : n ≤ 1/4) (hw : w ≤ 9/16)
    (hy : max (9/16-n) (2*n-5/64) + δ ≤ y) :
    w-y-n ≤ -δ ∧ 7/64+max 0 (1/4-n)+3*n+w-y-1 ≤ -δ ∧
    67/192+δ ≤ y := by
  obtain ⟨h₁,h₂⟩ := max_le_iff.mp (le_sub_iff_add_le.mpr hy)
  rw [max_eq_right (show 0 ≤ 1/4-n by linarith)]
  constructor
  · linarith
  constructor <;> linarith

theorem include_e {n b f y δ : ℝ} (hn : n ≤ 16/100) (hb : b ≤ 1/2)
    (hf : f ≤ 1/16) (hy : max (1/2-n) (2*n+3/64) + δ ≤ y) :
    b+f-y-(n+f) ≤ -δ ∧
    7/64+max 0 (1/4-(n+f))+3*(n+f)+(b+f)-y-1 ≤ -δ ∧
    67/192+δ ≤ y := by
  obtain ⟨h₁,h₂⟩ := max_le_iff.mp (le_sub_iff_add_le.mpr hy)
  rw [max_eq_right (show 0 ≤ 1/4-(n+f) by linarith)]
  constructor
  · linarith
  constructor <;> linarith

theorem two_slots {n y : ℝ} (hn : 127/1000 ≤ n) (hu : n ≤ 231/1000)
    (hy : 1-n ≤ 2*y) :
    9/16-n + 1/1000 ≤ y ∧ 2*n-5/64 + 1/1600 ≤ y := by
  constructor <;> linarith

theorem prefixMargin {n w y : ℝ} (hn : 231/1000 ≤ n) (hu : n ≤ 1/4)
    (hw : w ≤ 5151/10000) (hy : 3/8 ≤ y) :
    w-y-n ≤ -(9/100) ∧
    7/64+max 0 (1/4-n)+3*n+w-y-1 ≤ -(21/40000) := by
  rw [max_eq_right (show 0 ≤ 1/4-n by linarith)]
  constructor <;> linarith

#print axioms step_dvd
#print axioms line_card
#print axioms square_count
#print axioms six_only
#print axioms shorter_dual
#print axioms sqrt_factor
#print axioms normalized
#print axioms plain
#print axioms include_e
#print axioms two_slots
#print axioms prefixMargin

end GoldbachCollab.Moments.LongFactor
