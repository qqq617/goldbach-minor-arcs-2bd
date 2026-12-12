import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Note 298. Coefficients in the three conditions of moments/012.
    The letter n denotes the exponent of a partial product. -/
namespace GoldbachCollab.MajorBridge

def HalfFourth (n b e t : ℝ) : Prop :=
  3*(n+e)/2-1 ≤ -(15/100) ∧
  3*n-b+2*e-1-t ≤ -(5/10000) ∧
  n+e+3*t/2-1+7/128+max 0 (1/4-t)/2 ≤ -(5/10000)

def HalfSixth (n b e t : ℝ) : Prop :=
  3*(n+e)/2-1 ≤ -(13/100) ∧
  3*n-b+2*e-1-t ≤ -(2/1000) ∧
  n+e+3*t/2-1+7/192+2*max 0 (1/4-t)/3 ≤ -(7/100000)

theorem half_fourth_small {n b e s : ℝ} (hn : n ≤ 1/2) (hb : 111/256 ≤ b)
    (he : e ≤ 1/16) (hs : 167/1250 ≤ s) (hu : s ≤ 192/1000) :
    HalfFourth n b e (s+e) := by
  have ht : s+e ≤ (2545/10000) := by linarith
  have hm : max 0 (1/4-(s+e)) ≤ 2545/10000-(s+e) :=
    max_le (by linarith) (by linarith)
  unfold HalfFourth
  exact ⟨by linarith, by linarith, by linarith⟩

theorem half_fourth_large {n b e s : ℝ} (hn : n ≤ 1/2) (hb : 111/256 ≤ b)
    (he : e ≤ 1/16) (hs : 192/1000 ≤ s) (hu : s ≤ 1/4) :
    HalfFourth n b e s := by
  have hm : max 0 (1/4-s) ≤ 1/4-s := max_le (by linarith) (by linarith)
  unfold HalfFourth
  exact ⟨by linarith, by linarith, by linarith⟩

theorem half_any_slot_count {n b e s : ℝ} (hn : n ≤ 1/2) (hb : 111/256 ≤ b)
    (he : e ≤ 1/16) (hs : 167/1250 ≤ s) (hu : 2*s ≤ n) :
    HalfFourth n b e (if s ≤ 192/1000 then s+e else s) := by
  split
  · exact half_fourth_small hn hb he hs (by linarith)
  · exact half_fourth_large hn hb he (by linarith) (by linarith)

theorem three_slots_each {n m : ℝ} (hn : 1/2 ≤ n) (hn' : n ≤ 5255/10000)
    (hm : 99999/100000 ≤ m+n) (hm' : m+n ≤ 1) :
    n < 4*(167/1250) ∧ m < 4*(167/1250) ∧ m ≤ 1/2 ∧ 47449/100000 ≤ m := by
  repeat' first | apply And.intro | linarith

theorem three_slots_envelope {n m b e s : ℝ}
    (hn : 1/2 ≤ n) (ht : 99999/100000 ≤ m+n)
    (hb : m ≤ b+1/100000) (hq : b+e ≤ 21/40)
    (hu : n ≤ b+e+5/10000) (hs : n ≤ 3*s) (hr : s+2*(167/1250) ≤ n) :
    n ≤ 5255/10000 ∧ b ≥ 1-n-2/100000 ∧ e ≤ 5052/100000 ∧
    1/6 ≤ s ∧ s ≤ 2583/10000 := by
  repeat' first | apply And.intro | linarith

theorem three_slots_sixth {n b e s : ℝ}
    (hn : n ≤ 5255/10000) (hb : b ≥ 1-n-2/100000)
    (he : e ≤ 5052/100000) (hs : 1/6 ≤ s) (hr : s ≤ 2583/10000) :
    HalfSixth n b e (if s ≤ 206/1000 then s+e else s) := by
  have h : ∀ t : ℝ, t ≤ 2583/10000 →
      n+e+3*t/2-1+7/192+2*max 0 (1/4-t)/3 ≤ -(7/100000) := by
    intro t ht
    have h₁ : max 0 (1/4-t) ≤ 2583/10000-t := max_le (by linarith) (by linarith)
    linarith
  unfold HalfSixth
  split
  · exact ⟨by linarith, by linarith, h _ (by linarith)⟩
  · exact ⟨by linarith, by linarith, h _ hr⟩

theorem half_split_six {n m b e s t : ℝ}
    (hn : 1/2 ≤ n) (ht : 99999/100000 ≤ m+n) (ht' : m+n ≤ 1)
    (hb : 111/256 ≤ b) (he : e ≤ 1/16) (hq : b+e ≤ 21/40)
    (hu : n ≤ b+e+5/10000)
    (hs : n ≤ 3*s) (hr : s+2*(167/1250) ≤ n)
    (hl : 167/1250 ≤ t) (hl' : 2*t ≤ m) :
    (b+1/100000 ≤ m ∧ HalfFourth m b e (if t ≤ 192/1000 then t+e else t)) ∨
    (m ≤ b+1/100000 ∧ HalfSixth n b e (if s ≤ 206/1000 then s+e else s)) := by
  rcases le_total (b+1/100000) m with h|h
  · exact Or.inl ⟨h, half_any_slot_count (by linarith) hb he hl hl'⟩
  · obtain ⟨h₁,h₂,h₃,h₄,h₅⟩ := three_slots_envelope hn ht h hq hu hs hr
    exact Or.inr ⟨h, three_slots_sixth h₁ h₂ h₃ h₄ h₅⟩

end GoldbachCollab.MajorBridge
