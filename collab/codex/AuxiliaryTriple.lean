import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Int.ModEq
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge

/-! Sufficient real inequalities for the outer pair and the complementary triple. -/

set_option maxHeartbeats 1600000
variable {v q s f h a t b E B j k x y z w : ℝ}

def auxPower (v s : ℝ) : ℝ := max 0 (2*v-1-s)+0.0001

def auxData (v q s t : ℝ) : Prop :=
  0.529 ≤ q ∧ q ≤ 0.5625 ∧ q+0.0005 ≤ v ∧ v ≤ 0.625 ∧
  0.139 ≤ s ∧ s ≤ 0.27 ∧ v+q-1+0.01 ≤ s ∧ 0.278 ≤ v-s ∧ (0.57 ≤ v ∨ 0.339 ≤ v-s) ∧
  0 ≤ t ∧ t ≤ auxPower v s

def auxPrior (v q s t : ℝ) : Prop :=
  let a := auxPower v s
  let f := v-q
  let h := v+q-1
  let b := s+t
  let E := (v+q)/2+3*b/2-1
  0 < a ∧ a < f ∧ f+a < v-s ∧ h < s ∧ f+h-s < a ∧
    2*(7/64)*(h+s+a) < h ∧ E+7/64+f-a+h/2-s < -0.0001

def auxII (v q s t : ℝ) : Prop :=
  let b := s+t
  let E := (v+q)/2+3*b/2-1
  let j := min ((v-q)/2) (max 0 (3*(v-q+t)-25*s/32)/4)
  E+j+7/128+max 0 (0.25-b)/2 < -0.0001

def auxIII (v q s t : ℝ) : Prop :=
  let f := v-q
  let h := v+q-1
  let b := s+t
  let B := (v+q)/2+3*b/2-1+max 0 (0.25-b)
  let j := min (f/2) (max 0 (3*(f+t)-25*s/32)/4)
  let k := max 0 (b-h-6*b/17)/2
  s < 7*(s-h) ∧ b < 2*h ∧
    B+j+k < -0.0001 ∧
    B+max (7*b/64) (f/2)-(1/2-7/64)*(b-h) < -0.0001 ∧
    B+(f-h)/2+t < -0.0001 ∧ B+7*(b+t)/64-h/2 < -0.0001

theorem aux_power_eq (v s : ℝ) :
    s+auxPower v s = max s (2*v-1)+0.0001 := by
  unfold auxPower
  by_cases ht : s ≤ 2*v-1
  · rw [max_eq_right ht, max_eq_right (show 0 ≤ 2*v-1-s by linarith)]
    ring
  · rw [max_eq_left (le_of_not_ge ht), max_eq_left (show 2*v-1-s ≤ 0 by linarith)]
    ring

theorem aux_prior (data : auxData v q s t) : auxPrior v q s t := by
  obtain ⟨_,_,_,_,_,_,_,_,hv,_,_⟩ := data
  have hh : s+auxPower v s ≤ 0.2701 := by
    rw [aux_power_eq]
    have hmax : max s (2*v-1) ≤ 0.27 := max_le (by linarith) (by linarith)
    linarith
  have hr : 2*(7/64)*(v+q-1+s+auxPower v s) < v+q-1 := by
    rw [show v+q-1+s+auxPower v s = v+q-1+(s+auxPower v s) by ring, aux_power_eq]
    rcases max_choice s (2*v-1) with h|h <;> rw [h] <;> rcases hv with hv|hv <;> linarith
  have hl : 0 < auxPower v s := by
    unfold auxPower
    have := le_max_left (0:ℝ) (2*v-1-s)
    linarith
  have hf : auxPower v s < v-q := by
    unfold auxPower
    rcases max_choice (0:ℝ) (2*v-1-s) with h|h <;> rw [h] <;> linarith
  have hd : 2*v-1-s < auxPower v s := by
    unfold auxPower
    have := le_max_right (0:ℝ) (2*v-1-s)
    linarith
  unfold auxPrior
  dsimp only
  repeat' apply And.intro
  all_goals linarith

theorem aux_small_pair (data : auxData v q s t) (hv : v ≤ 0.60) (hs : 0.365 ≤ v-s) :
    auxII v q s t := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,ht⟩ := data
  have hbt : s+t ≤ max s (2*v-1)+0.0001 := by
    rw [← aux_power_eq]
    linarith
  have hb : s+t ≤ 0.2351 := by
    have hm : max s (2*v-1) ≤ 0.235 := max_le (by linarith) (by linarith)
    linarith
  unfold auxII
  dsimp only
  rw [max_eq_right (show 0 ≤ 0.25-(s+t) by linarith)]
  by_cases small : s+t ≤ 0.215
  · have := min_le_left ((v-q)/2) (max 0 (3*(v-q+t)-25*s/32)/4)
    linarith
  · have hsm : 2*v-1 ≤ s := by
      by_contra! h
      rw [max_eq_right h.le] at hbt
      linarith
    rw [max_eq_left hsm] at hbt
    have := min_le_right ((v-q)/2) (max 0 (3*(v-q+t)-25*s/32)/4)
    rcases max_choice (0:ℝ) (3*(v-q+t)-25*s/32) with h|h <;>
      rw [h] at this ⊢ <;> linarith

theorem aux_inverse_lengths (hs : s < 7*(s-h))
    (hd : b ≤ t) (hu : s+t < 2*h) :
    s+t-b < 7*(s+t-h-b) ∧ 2*(s+t-h-b) ≤ s+t-b + max 0 (-b) ∧
    s+t-h-b-6*(s+t-b)/17 = s+t-h-6*(s+t)/17-11*b/17 := by
  have := le_max_right (0:ℝ) (-b)
  repeat' apply And.intro
  all_goals linarith

theorem aux_shift {c g d l u p r z b : ℤ} (hd : d = c*l+g*z)
    (ha : (l+g*b)*p = 1+g*r*u) :
    d*p-c = g*((z-c*b)*p+c*r*u) := by
  rw [hd]
  linear_combination c*ha

theorem aux_lift {c g r p z l b y m : ℤ} (hz : z = c*b+r*y)
    (ha : (l+g*b)*p=1+g*r*m) :
    (c*l+g*z)*p-c = g*r*(c*m+y*p) := by
  rw [hz]
  linear_combination c*ha

def auxEnvelope (v q s t m : ℝ) : Prop :=
  0.25 ≤ m ∧ s+t ≤ m ∧
  1.5*m + max ((v+q-1)/2) (11*m/34) +
    max 0 (3*(v-q+t)-25*s/32)/4 < 0.4999

theorem aux_envelope_III {m : ℝ} (env : auxEnvelope v q s t m)
    (hb : s+t ≤ 0.2701) (ht : t ≤ 0.032)
    (hv : v ≤ 0.625) (_hq : 0.529 ≤ q) (hq' : q ≤ 0.5625)
    (hr : s < 7*(s-(v+q-1))) (hp : s+t < 2*(v+q-1)) :
    auxIII v q s t := by
  obtain ⟨hm,hb',hbm⟩ := env
  unfold auxIII
  dsimp only
  refine ⟨hr,hp,?_,?_,?_,?_⟩
  · have hc : 3*(s+t)/2+max 0 (0.25-(s+t)) ≤ 1.5*m := by
      rcases max_choice (0:ℝ) (0.25-(s+t)) with he|he <;> rw [he] <;> linarith
    have hk : (v+q-1)/2 + max 0 (s+t-(v+q-1)-6*(s+t)/17)/2 ≤
        max ((v+q-1)/2) (11*m/34) := by
      have ha := le_max_left ((v+q-1)/2) (11*m/34)
      have hc' := le_max_right ((v+q-1)/2) (11*m/34)
      rcases max_choice (0:ℝ) (s+t-(v+q-1)-6*(s+t)/17) with he|he <;>
        rw [he] <;> linarith
    have hj := min_le_right ((v-q)/2) (max 0 (3*(v-q+t)-25*s/32)/4)
    linarith only [hbm,hc,hk,hj]
  · rcases le_total (0.25:ℝ) (s+t) with ha|ha
    · rw [max_eq_left (show 0.25-(s+t) ≤ 0 by linarith)]
      rcases max_choice (7*(s+t)/64) ((v-q)/2) with hm|hm <;> rw [hm] <;> linarith
    · rw [max_eq_right (show 0 ≤ 0.25-(s+t) by linarith)]
      rcases max_choice (7*(s+t)/64) ((v-q)/2) with hm|hm <;> rw [hm] <;> linarith
  · rcases le_total (0.25:ℝ) (s+t) with ha|ha
    · rw [max_eq_left (show 0.25-(s+t) ≤ 0 by linarith)]
      linarith
    · rw [max_eq_right (show 0 ≤ 0.25-(s+t) by linarith)]
      linarith
  · rcases le_total (0.25:ℝ) (s+t) with ha|ha
    · rw [max_eq_left (show 0.25-(s+t) ≤ 0 by linarith)]
      linarith
    · rw [max_eq_right (show 0 ≤ 0.25-(s+t) by linarith)]
      linarith

def auxFour (x y z w q : ℝ) : Prop :=
  0.13938 ≤ x ∧ x ≤ y ∧ y ≤ z ∧ z ≤ w ∧ x+y+z+w=1 ∧
  0.529 ≤ q ∧ q ≤ 0.5625 ∧ x+w ≤ q+0.00021 ∧ 1.99969 ≤ 6*x+2*q+7/96

theorem aux_four_pair_small (p : auxFour x y z w q)
    (hw : 0.365 ≤ w) (hl : q+0.0005 ≤ y+w) (hu : y+w ≤ 0.60)
    (ht : 0 ≤ t) (ht' : t ≤ auxPower (y+w) y) :
    auxPrior (y+w) q y t ∧ auxII (y+w) q y t := by
  obtain ⟨_,_,_,_,_,_,_,_,_⟩ := p
  have h : auxData (y+w) q y t :=
    ⟨by linarith, by linarith, hl, by linarith, by linarith, by linarith,
     by linarith, by linarith, Or.inr (by linarith), ht, ht'⟩
  exact ⟨aux_prior h, aux_small_pair h hu (by linarith)⟩

theorem aux_high_pair_envelope (p : auxFour x y z w q) (hw : w ≤ 0.375)
    (hv : 0.60 ≤ y+w) (ht : t ≤ 0.0001) :
    auxEnvelope (y+w) q y t (max 0.25 (y+0.0001)) := by
  obtain ⟨_,_,_,_,_,_,_,_,_⟩ := p
  refine ⟨le_max_left ..,le_trans (show y+t ≤ y+0.0001 by linarith) (le_max_right _ _),?_⟩
  rcases le_total (0.25:ℝ) (y+0.0001) with ha|ha
  · rw [max_eq_right ha]
    rcases max_choice ((y+w+q-1)/2) (11*(y+0.0001)/34) with he|he <;>
      rw [he] <;> rcases max_choice (0:ℝ) (3*(y+w-q+t)-25*y/32) with hj|hj <;>
        rw [hj] <;> linarith
  · rw [max_eq_left ha]
    rcases max_choice ((y+w+q-1)/2) (11*0.25/34) with he|he <;>
      rw [he] <;> rcases max_choice (0:ℝ) (3*(y+w-q+t)-25*y/32) with hj|hj <;>
        rw [hj] <;> linarith

theorem aux_four_pair_high (p : auxFour x y z w q)
    (hw : w ≤ 0.375) (hv : 0.60 ≤ y+w)
    (ht : 0 ≤ t) (ht' : t ≤ auxPower (y+w) y) :
    auxPrior (y+w) q y t ∧ auxIII (y+w) q y t := by
  have p' := p
  obtain ⟨_,_,_,_,_,_,_,_,_⟩ := p
  have h : auxData (y+w) q y t :=
    ⟨by linarith, by linarith, by linarith, by linarith, by linarith, by linarith,
     by linarith, by linarith, Or.inl (by linarith), ht, ht'⟩
  have ht0 : t ≤ 0.0001 := by
    unfold auxPower at ht'
    rw [max_eq_left (show 2*(y+w)-1-y ≤ 0 by linarith)] at ht'
    linarith
  refine ⟨aux_prior h,aux_envelope_III (aux_high_pair_envelope p' hw hv ht0)
      ?_ ?_ ?_ ?_ ?_ ?_ ?_⟩
  all_goals linarith


def auxTripleBox (q z w : ℝ) : Prop :=
  0.529 ≤ q ∧ q ≤ 0.5625 ∧ 0.375 ≤ w ∧ 0.13917 ≤ q-w ∧
  1-q-0.00021 ≤ 2*z ∧ z ≤ 0.27 ∧ 0.60 ≤ z+w ∧
  (z ≤ 0.262 ∨ 0.177 ≤ q-w)

theorem aux_triple_envelope (p : auxTripleBox q z w)
    (ht : t ≤ auxPower (1-w) z) :
    auxEnvelope (1-w) q z t (max 0.25 z + 0.0001) := by
  obtain ⟨_,_,_,_,_,_,_,hl⟩ := p
  have hu : z+t ≤ max 0.25 z + 0.0001 := by
    have hmax : max z (2*(1-w)-1) ≤ max 0.25 z :=
      max_le (le_max_right ..) (le_trans (show 2*(1-w)-1 ≤ 0.25 by linarith) (le_max_left ..))
    have ha := aux_power_eq (1-w) z
    linarith
  have hm : 0.25 ≤ max (0.25:ℝ) z := le_max_left ..
  refine ⟨by linarith,hu,?_⟩
  rcases le_total z 0.25 with ha|ha
  · rw [max_eq_left ha] at hu ⊢
    rcases max_choice ((1-w+q-1)/2) (11*(0.25+0.0001)/34) with he|he <;>
      rw [he] <;> rcases max_choice (0:ℝ) (3*(1-w-q+t)-25*z/32) with hj|hj <;>
        rw [hj] <;> linarith
  · rw [max_eq_right ha] at hu ⊢
    rcases max_choice ((1-w+q-1)/2) (11*(z+0.0001)/34) with he|he <;>
      rw [he] <;> rcases max_choice (0:ℝ) (3*(1-w-q+t)-25*z/32) with hj|hj <;>
        rw [hj] <;> rcases hl with hl|hl <;> linarith

theorem aux_triple_bound (p : auxTripleBox q z w) (ht : 0 ≤ t)
    (ht' : t ≤ auxPower (1-w) z) :
    auxPrior (1-w) q z t ∧ auxIII (1-w) q z t := by
  have env := aux_triple_envelope p ht'
  obtain ⟨_,_,_,_,_,_,_,_⟩ := p
  have hu : z+t ≤ 0.2701 := by
    have ha := aux_power_eq (1-w) z
    have hm : max z (2*(1-w)-1) ≤ 0.27 := max_le (by linarith) (by linarith)
    linarith
  have hsmall : t ≤ 0.032 := by
    unfold auxPower at ht'
    rcases max_choice (0:ℝ) (2*(1-w)-1-z) with he|he <;> rw [he] at ht' <;> linarith
  have h : auxData (1-w) q z t :=
    ⟨by linarith, by linarith, by linarith, by linarith, by linarith, by linarith,
     by linarith, by linarith, Or.inl (by linarith), ht, ht'⟩
  refine ⟨aux_prior h,aux_envelope_III env hu hsmall ?_ ?_ ?_ ?_ ?_⟩
  all_goals linarith

theorem aux_triple_choice (p : auxFour x y z w q) (hw : 0.375 ≤ w)
    (hc : 0.60 ≤ y+w ∨ (y+w ≤ q+0.0005 ∧ 0.355 ≤ x+y)) :
    auxTripleBox q z w := by
  obtain ⟨_,_,_,_,_,_,_,_,_⟩ := p
  unfold auxTripleBox
  rcases hc with h|⟨h,h'⟩
  · refine ⟨?_,?_,?_,?_,?_,?_,?_,Or.inl ?_⟩
    all_goals linarith
  · refine ⟨?_,?_,?_,?_,?_,?_,?_,Or.inr ?_⟩
    all_goals linarith

theorem aux_covered (p : auxFour x y z w q)
    (hc : 0.60 ≤ y+w ∨ (0.365 ≤ w ∧ q+0.0005 ≤ y+w) ∨
        (0.375 ≤ w ∧ 0.355 ≤ x+y)) :
    ∃ v s, ((v=y+w ∧ s=y) ∨ (v=1-w ∧ s=z)) ∧
      ∀ t, 0 ≤ t → t ≤ auxPower v s →
        auxPrior v q s t ∧ (auxII v q s t ∨ auxIII v q s t) := by
  by_cases hi : 0.60 ≤ y+w
  · rcases le_total w 0.375 with hw|hw
    · refine ⟨y+w,y,Or.inl ⟨rfl,rfl⟩,?_⟩
      intro t h h'
      exact (aux_four_pair_high p hw hi h h').imp_right Or.inr
    · refine ⟨1-w,z,Or.inr ⟨rfl,rfl⟩,?_⟩
      intro t h h'
      exact (aux_triple_bound (aux_triple_choice p hw (.inl hi)) h h').imp_right Or.inr
  · by_cases hm : q+0.0005 ≤ y+w
    · have hw : 0.365 ≤ w := by rcases hc with h|⟨h,_⟩|⟨h,_⟩ <;> linarith
      refine ⟨y+w,y,Or.inl ⟨rfl,rfl⟩,?_⟩
      intro t h h'
      exact (aux_four_pair_small p hw hm (le_of_not_ge hi) h h').imp_right Or.inl
    · have h0 : 0.375 ≤ w ∧ 0.355 ≤ x+y :=
        hc.resolve_left hi |>.resolve_left (fun h => hm h.2)
      refine ⟨1-w,z,Or.inr ⟨rfl,rfl⟩,?_⟩
      intro t h h'
      have h1 := aux_triple_choice p h0.1 (Or.inr ⟨le_of_not_ge hm,h0.2⟩)
      exact (aux_triple_bound h1 h h').imp_right Or.inr

end GoldbachCollab.MajorBridge
end
