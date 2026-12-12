import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! Algebraic numerator and real-variable exponent lemmas for 010–011. -/
namespace GoldbachCollab.Moments.Switch

theorem cubeNumerator {R : Type*} [CommRing R] (a b z : R) :
    a*(1-b*z)^3 - b*(1-a*z)^3 =
    (a-b)*(1 - 3*a*b*z^2 + a*b*(a+b)*z^3) := by ring

theorem firstSmall {q v n z : ℚ} (hv : 0 ≤ v) (hn : n ≤ 3*q/2+3*v)
    (hz : -q/2 ≤ z) :
    25*z/32+3*(n-q-z)/2 ≤ 71*q/64+5*v := by linarith

theorem firstLarge {q v n z : ℚ} (hv : 0 ≤ v) (hn : n ≤ 3*q/2+3*v)
    (hz : 0 ≤ z) :
    7*v/2-z+3*(n-q-z)/2+3*max z (2*v)/2 ≤ 3*q/4+11*v-z := by
  rcases le_total z (2*v) with h|h
  · rw [max_eq_right h]
    linarith
  · rw [max_eq_left h]
    linarith

theorem firstTail {q v n : ℚ} (hq : 0 ≤ q) (hv : 0 ≤ v) (hn : n ≤ 3*q/2+3*v) :
    max q n -25*q/64 ≤ 71*q/64+5*v := by
  rcases le_total q n with h|h
  · rw [max_eq_right h]
    linarith
  · rw [max_eq_left h]
    linarith

def second (k z : ℚ) :=
  min (k/2-z) (max (71/64+(k-3)/2+25*z/64) (3/4+(k-3)/2+15*z/4))

theorem secondBound (k z : ℚ) : second k z ≤ k/2-3/19 := by
  unfold second
  rcases le_total z (3/19) with h|h
  · apply min_le_of_right_le
    apply max_le <;> linarith
  · apply min_le_of_left_le
    linarith

theorem secondAttained (k : ℚ) : second k (3/19) = k/2-3/19 := by
  unfold second
  rw [min_eq_left]
  apply le_max_of_le_right
  linarith

theorem bothMoments (z : ℚ) :
    second 3 z ≤ 51/38 ∧ second 4 z ≤ 35/19 ∧ 35/19 ≤ (19/10 : ℚ) := by
  have h3 := secondBound 3 z
  have h4 := secondBound 4 z
  constructor
  · linarith
  constructor <;> linarith

theorem repeated {s t : ℚ} (hs : 126/1000 ≤ s) (ht : t ≤ s+1/16) :
    (39/64)*t-s+7/384-max 0 (1/2-2*t)/12 ≤ -(1211/384000) := by
  have h := le_max_right (0:ℚ) (1/2-2*t)
  linarith

def errorTerm (n e t : ℚ) := n+e+3*t/2-1+7/192+2/3*max 0 (1/4-t)

theorem fourNonzero {n e s : ℚ} (hn : n ≤ 257/500)
    (he : e ≤ 1/16) (hs : 2*s ≤ n) :
    errorTerm n e s ≤ -(37/24000) := by
  unfold errorTerm
  rcases le_total 0 (1/4-s) with h|h
  · rw [max_eq_right h]
    linarith
  · rw [max_eq_left h]
    linarith

theorem sixNonzero {n e s : ℚ} (hn : n ≤ 257/500) (he : e ≤ 1/16)
    (hp : 111/256 ≤ n) (hs : 3*s ≤ 5*n-2 ∨ 3*s ≤ 1-n) :
    errorTerm n e (s+e) ≤ -(199/24000) := by
  have hs' : s ≤ 19/100 := by rcases hs with h|h <;> linarith
  unfold errorTerm
  rcases le_total 0 (1/4-(s+e)) with h|h
  · rw [max_eq_right h]
    linarith
  · rw [max_eq_left h]
    linarith

theorem fourDiagonal {n p e s : ℚ} (hn : n ≤ 257/500) (hp : 111/256 ≤ p)
    (he : e ≤ 1/16) (hs : 1-n ≤ 2*s ∨ n ≤ 1/2 ∧ 3*n-1 ≤ 2*s) :
    3*n-1-p+2*e-s ≤ -(307/32000) := by
  rcases hs with h|⟨h,h'⟩ <;> linarith

theorem sixDiagonal {n p e s : ℚ} (hn : n ≤ 257/500) (hp : 111/256 ≤ p)
    (he : e ≤ 1/16) (hs : n ≤ 3*s) :
    3*n-1-p+2*e-(s+e) ≤ -(41/96000) := by linarith

theorem mixedError {n e : ℚ} (hn : n ≤ 257/500) (he : e ≤ 1/16) :
    3*(n+e)/2-1 ≤ -(541/4000) := by linarith

theorem topFour {a b c d : ℚ} (hu : a+b+c+d=1)
    (h1 : a ≤ b) (h2 : b ≤ c) (h3 : c ≤ d) :
    1-(c+d) ≤ 2*c ∧ 2*c ≤ c+d := by constructor <;> linarith

theorem bottomFour {a b c d : ℚ} (hu : a+b+c+d=1)
    (h1 : a ≤ b) (h2 : b ≤ c) (h3 : c ≤ d) :
    a+b ≤ 1/2 ∧ 3*(a+b)-1 ≤ 2*a ∧ 2*a ≤ a+b := by
  constructor
  · linarith
  constructor <;> linarith

theorem topSix {a b c d e f : ℚ} (hu : a+b+c+d+e+f=1)
    (h1 : a ≤ b) (h2 : b ≤ c) (h3 : c ≤ d) (h4 : d ≤ e) (h5 : e ≤ f) :
    d+e+f ≤ 3*f ∧ 3*f ≤ 5*(d+e+f)-2 := by constructor <;> linarith

theorem bottomSix {a b c d e f : ℚ} (hu : a+b+c+d+e+f=1)
    (h1 : a ≤ b) (h2 : b ≤ c) (h3 : c ≤ d) (h4 : d ≤ e) (h5 : e ≤ f) :
    a+b+c ≤ 1/2 ∧ a+b+c ≤ 3*c ∧ 3*c ≤ 1-(a+b+c) := by
  constructor
  · linarith
  constructor <;> linarith

#print axioms cubeNumerator
#print axioms firstSmall
#print axioms firstLarge
#print axioms firstTail
#print axioms secondBound
#print axioms secondAttained
#print axioms bothMoments
#print axioms repeated
#print axioms fourNonzero
#print axioms sixNonzero
#print axioms fourDiagonal
#print axioms sixDiagonal
#print axioms mixedError
#print axioms topFour
#print axioms bottomFour
#print axioms topSix
#print axioms bottomSix

end GoldbachCollab.Moments.Switch
