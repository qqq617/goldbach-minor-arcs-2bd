import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace GoldbachCollab.LeftPrimeFullModulus

-- Eq. (5) with inverses i of c mod q and j of u = ds mod c.
-- The difference of the cleared phase numerators is divisible by c*q.
theorem phaseNumerator {c q u f i j z w : ℤ} (hd : c-u=q*f)
    (hi : c*i=1+q*z) (hj : u*j=1+c*w) :
    c*q ∣ c*i-1-q*f*j := by
  have hq : q*(z-f*j) = c*(i-j+w) := by
    linear_combination j*hd - hi + hj
  refine ⟨i*(z-f*j)-z*(i-j+w), ?_⟩
  have hx : z-f*j = c*(i*(z-f*j)-z*(i-j+w)) := by
    linear_combination -(z-f*j)*hi - z*hq
  linear_combination hi + q*hx

-- On d = g*y mod c the g in the numerator cancels without dividing by k.
theorem changeOfVariables {c d y g z u v a b t : ℤ}
    (hd : d=g*y+c*a) (hu : d*z*u=1+c*b) (hv : y*z*v=1+c*t) :
    c ∣ g*u-v := by
  refine ⟨b*v - a*z*u*v - g*u*t, ?_⟩
  linear_combination v*hu - z*u*v*hd - g*u*hv

theorem mergedNumerator (s t h j : ℤ) :
    h*t-j*s = h*(t-s)+(h-j)*s := by ring

theorem leftOrder {x y z : ℚ} (hx : 199/1000 ≤ x) (hy : 204/1000 ≤ y)
    (hz : z ≤ 396/1000) : z+7/1000 ≤ x+y := by linarith

theorem scaleRanges {s d m q : ℚ} (hs : 199/1000 ≤ s) (hs' : s ≤ 201/1000)
    (hd : 394/1000 ≤ d) (hd' : d ≤ 396/1000)
    (hm : 403/1000 ≤ m) (hm' : m ≤ 407/1000)
    (hq : 537/1000 ≤ q) (hq' : q ≤ 543/1000) :
    50/1000 ≤ d+s-q ∧ d+s-q ≤ 60/1000 ∧
    130/1000 ≤ q-m ∧ q-m ≤ 140/1000 ∧
    (d+s)/2-m ≤ -(1045/10000) := by
  constructor
  · linarith
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

theorem normReduction (s d g h : ℚ) :
    (g+(d+s)+d)+(2*d+3*s-g)=4*(d+s) ∧
    (d+s)+d+s+h-(2*d+3*s-g)=g+h-s ∧
    2*s+(d+s-g)+(g+s)/2+h-(2*d+3*s-g)=h+(g+s)/2-d := by
  constructor
  · ring
  constructor <;> ring

theorem diagonal {s d m q : ℚ}
    (hd : d ≤ 396/1000) (hm : 403/1000 ≤ m) :
    (d+s-q)+(q-m)-s ≤ -(7/1000) := by linarith

theorem shortFrequencies {s h f : ℚ} (hs : 199/1000 ≤ s) (hs' : s ≤ 201/1000)
    (hh : 130/1000 ≤ h) (hh' : h ≤ 140/1000) (hf : f ≤ 60/1000) :
    h < s ∧ f+h/2 < s ∧ h+1/10000 < s ∧
    (7/32)*(h+s)-h < -(55/1000) := by
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

theorem spectral {s d f g h : ℚ} (hs : s ≤ 201/1000) (hd : 394/1000 ≤ d)
    (hf : f ≤ 60/1000) (hg : g ≤ f) (hh : h ≤ 140/1000) :
    7/64+h+(g+s)/2-d+(7/64)*(f-g) ≤ -(14125/1000000) := by linarith

theorem residueCost : -(7:ℚ)/1000/2 + 2/10000 = -(33/10000) := by norm_num

-- Exact endpoints for (13)-(14), after the sign and the intervals are fixed.
theorem movingEndpoints {A n q t lo hi : ℤ} (hq : 0 < q) (h : A = n+q*t) :
    (lo ≤ t ∧ t ≤ hi) ↔ (A-q*hi ≤ n ∧ n ≤ A-q*lo) := by
  constructor
  · rintro ⟨hl, hu⟩
    exact ⟨by nlinarith [mul_le_mul_of_nonneg_left hu hq.le],
      by nlinarith [mul_le_mul_of_nonneg_left hl hq.le]⟩
  · rintro ⟨hl, hu⟩
    constructor
    · by_contra! hf
      linarith [mul_lt_mul_of_pos_left hf hq]
    · by_contra! hf
      linarith [mul_lt_mul_of_pos_left hf hq]

theorem cellEndpoints {A q lo hi x y : ℤ} (h : x ≤ y) :
    (∀ n : ℤ, x ≤ n → n ≤ y → A-q*hi ≤ n ∧ n ≤ A-q*lo) ↔
    (A-x ≤ q*hi ∧ q*lo ≤ A-y) := by
  constructor
  · intro hp
    exact ⟨by linarith [(hp x le_rfl h).1], by linarith [(hp y h le_rfl).2]⟩
  · rintro ⟨hl, hu⟩ n hn hn'
    constructor <;> linarith

theorem convexE {A b lo hi x y i j k : ℤ}
    (hb : 0 ≤ b) (hl : 0 ≤ lo) (hh : 0 ≤ hi)
    (hij : i ≤ j) (hjk : j ≤ k) (hi1 : A-x ≤ b*i*hi) (hk2 : b*k*lo ≤ A-y) :
    A-x ≤ b*j*hi ∧ b*j*lo ≤ A-y :=
  ⟨hi1.trans (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hij hb) hh),
    (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hjk hb) hl).trans hk2⟩

end GoldbachCollab.LeftPrimeFullModulus

#print axioms GoldbachCollab.LeftPrimeFullModulus.phaseNumerator
#print axioms GoldbachCollab.LeftPrimeFullModulus.changeOfVariables
#print axioms GoldbachCollab.LeftPrimeFullModulus.mergedNumerator
#print axioms GoldbachCollab.LeftPrimeFullModulus.leftOrder
#print axioms GoldbachCollab.LeftPrimeFullModulus.scaleRanges
#print axioms GoldbachCollab.LeftPrimeFullModulus.normReduction
#print axioms GoldbachCollab.LeftPrimeFullModulus.diagonal
#print axioms GoldbachCollab.LeftPrimeFullModulus.shortFrequencies
#print axioms GoldbachCollab.LeftPrimeFullModulus.spectral
#print axioms GoldbachCollab.LeftPrimeFullModulus.residueCost
#print axioms GoldbachCollab.LeftPrimeFullModulus.movingEndpoints
#print axioms GoldbachCollab.LeftPrimeFullModulus.cellEndpoints
#print axioms GoldbachCollab.LeftPrimeFullModulus.convexE
