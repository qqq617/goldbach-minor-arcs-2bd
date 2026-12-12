import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Exponents are exact rationals. No analytic estimates are postulated here. -/
namespace GoldbachCollab.Moments.Ranges

theorem oldLevelCosts {x : ℚ} (hx : 127/1000 ≤ x) :
    7/64 - x ≤ 7/96 ∧ 7/64 - x/2 ≤ 7/96 ∧
    7/32 - 2*x ≤ 7/96 ∧ 7/32 - (2-7/32)*x ≤ 7/96 := by
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

theorem threePrimeLevel {x : ℚ} (h : 127/1000 ≤ x) (h' : x ≤ 167/1250) :
    -x+7/96+2/3*max 0 (1/2-3*x)+max 0 ((6-3)*x*(3/2)-3*x)/3 =
      13/32 - (5/2)*x := by
  rw [max_eq_right (by linarith : 0 ≤ 1/2-3*x),
      max_eq_right (by linarith : 0 ≤ (6-3)*x*(3/2)-3*x)]
  linarith

theorem fourPrimeLevel {x : ℚ} (h : 127/1000 ≤ x) :
    7/96+2/3*max 0 (1/2-4*x)+max 0 ((6-4)*x*(3/2)-4*x)/3 =
      7/96 := by
  rw [max_eq_left (by linarith : 1/2-4*x ≤ 0),
      max_eq_left (by linarith : (6-4)*x*(3/2)-4*x ≤ 0)]
  linarith

theorem badTriple {u v : ℕ} (hu : 0 < u) (h : u = 1 → v = 1) :
    3 ≤ 2*u + v := by omega

theorem shortExtension {x e : ℚ} (h : x ≤ 167/1250) (he : e ≤ 1/16) :
    -1+6*x+2*e + max (7/96) (13/32 - 5*x/2) ≤ -(29/60000) := by
  rcases le_total (7/96) (13/32 - 5*x/2) with hh|hh
  · rw [max_eq_right hh]
    linarith
  · rw [max_eq_left hh]
    linarith

def loss (t : ℚ) := 7/128+max 0 (1/4-t)/2

theorem lossMonotone {t u : ℚ} (htu : t ≤ u) :
    loss t + 3*t/2 ≤ loss u + 3*u/2 := by
  unfold loss
  rcases le_total (0:ℚ) (1/4-t) with a|a
  · rw [max_eq_right a]
    have h := le_max_right (0:ℚ) (1/4-u)
    linarith
  · rw [max_eq_left a]
    have h := le_max_left (0:ℚ) (1/4-u)
    linarith

theorem normalize {n p e t : ℚ} :
    (e+(n+e)/2-(1-n) = 3*(n+e)/2-1) ∧
    (2*(n-p)+(p+2*e+n-1)-t = 3*n-1-p+2*e-t) ∧
    (loss t+(n-p)+(p+2*e+n-1)+t/2-(n+e-t) =
      loss t+n+e+3*t/2-1) := by
  constructor
  · linarith
  constructor <;> linarith

theorem lowRepeated {s t : ℚ} (hs : 126/1000 ≤ s) (ht : t ≤ s+1/16) :
    (1/2+7/64)*t-s ≤ -(1/100) := by linarith

theorem fourSlots {n p e s : ℚ} (hn : n ≤ 504/1000) (hp : 111/256 ≤ p)
    (he : e ≤ 1/16) (hs : 248/1000 ≤ s) (hs' : s ≤ 252/1000) :
    3*(n+e)/2-1 ≤ -(15025/100000) ∧
    3*n-1-p+2*e-s ≤ -(4459375/100000000) ∧
    loss s+n+e+3*s/2-1 ≤ -(8125/10000000) := by
  have h := lossMonotone hs'
  unfold loss at *
  norm_num at h
  constructor
  · linarith
  constructor <;> linarith

theorem sixSlots {n p e s : ℚ} (hn : n ≤ 510/1000) (hp : 111/256 ≤ p)
    (he : e ≤ 1/16) (hs : 1635/10000 ≤ s) (hs' : s ≤ 170/1000) :
    3*(n+e)/2-1 ≤ -(14125/100000) ∧
    3*n-1-p+2*e-(s+e) ≤ -(459375/100000000) ∧
    loss (s+e)+n+e+3*(s+e)/2-1 ≤ -(153125/10000000) := by
  have h := lossMonotone (show s+e ≤ 170/1000+1/16 by linarith)
  unfold loss at *
  norm_num at h
  constructor
  · linarith
  constructor <;> linarith


#print axioms oldLevelCosts
#print axioms threePrimeLevel
#print axioms fourPrimeLevel
#print axioms badTriple
#print axioms shortExtension
#print axioms lossMonotone
#print axioms normalize
#print axioms lowRepeated
#print axioms fourSlots
#print axioms sixSlots

end GoldbachCollab.Moments.Ranges
