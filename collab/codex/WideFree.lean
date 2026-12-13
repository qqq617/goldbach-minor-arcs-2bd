import FreeSlot

noncomputable section
namespace GoldbachCollab.MajorBridge

/-! Bounds at the endpoints of the wider five-prime correction. -/

set_option maxHeartbeats 1900000

variable {q x y z w p e b : ℝ}

def wideFour (x y z w q p e : ℝ) : Prop :=
  0.13938 ≤ x ∧ x ≤ y ∧ y ≤ z ∧ z ≤ w ∧ x+y+z+w=1 ∧
  q=p+e ∧ p ≤ 0.5 ∧ e ≤ 0.0625 ∧ 0.529 ≤ q ∧ q ≤ 0.5625 ∧
  x+w ≤ q+0.00021 ∧ y+z ≤ q+0.00021 ∧ y+w ≤ 0.60 ∧
  (w ≤ 0.365 ∨ y+w ≤ q+0.0005)

theorem wide_free_endpoint (hs : wideFour x y z w q p e)
    (hz : z ≤ 0.27475) :
    w ≤ 0.40075 ∧ w+0.00005 ≤ 3*0.1336 ∧ w-0.13937 ≤ 0.26138 ∧
       0.10 ≤ q-w ∧ q+w ≤ 0.96325 := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,hh⟩ := hs
  rcases hh with h|h
  all_goals repeat' apply And.intro
  all_goals linarith

theorem wide_free_bottom (h : freeSlotRange q w b) :
    0.2792 ≤ w := by
  obtain ⟨h₁,h₂,h₃,h₄,h₅,h₆,h₇⟩ := h
  have h₈ := le_max_left (0:ℝ) (0.25-b)
  have h₉ := le_max_left (0:ℝ) (b+2*w-1)
  linarith

theorem wide_free_next (hs : wideFour x y z w q p e)
    (hz : z ≤ 0.27475) (hw : 0.3442 ≤ w) (hy : q+0.0005 ≤ y+w) :
    freeSlotRange q w y := by
  have he := wide_free_endpoint hs hz
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := hs
  obtain ⟨_,_,_,_,_⟩ := he
  apply free_slot_range <;> linarith

theorem wide_free_inner (hs : wideFour x y z w q p e)
    (hz : z ≤ 0.27475) (hl : 0.265 ≤ z) (hw : 0.3442 ≤ w)
    (hy : y+w ≤ q+0.0005) : freeSlotRange q w (x+e) := by
  have he := wide_free_endpoint hs hz
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩ := hs
  obtain ⟨_,_,_,_,_⟩ := he
  apply free_slot_range <;> linarith

theorem wide_free_choice (hs : wideFour x y z w q p e)
    (hz : z ≤ 0.27475) (hw : 0.3442 ≤ w) :
    freeSlotRange q w z ∨ freeSlotRange q w y ∨ freeSlotRange q w (x+e) := by
  rcases le_total z 0.265 with h|h
  · apply free_slot_covered
    obtain ⟨hx,hy,hz',_,ht,hq,hp,he,hL,hQ,hi,hj,hm,hr⟩ := hs
    exact ⟨hx,hy,hz',h,ht,hw,hq,hp,he,hL,hQ,hi,hj,hm,hr⟩
  right
  rcases le_total (q+0.0005) (y+w) with h'|h'
  · exact Or.inl (wide_free_next hs hz hw h')
  · exact Or.inr (wide_free_inner hs hz h hw h')

theorem wide_free_product (hs : wideFour x y z w q p e)
    (hw : 0.3746 ≤ w) :
    x ≤ 0.1884 ∧ w ≤ 0.42333 ∧
    (2*w-max (x+y) z+q ≥ 0.9995 →
      0.3748 ≤ w ∧ 1.9995-q-3*w ≤ z ∧ z ≤ 2*w+q-0.9995) := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,hh⟩ := hs
  have hi := le_max_left (x+y) z
  have hj := le_max_right (x+y) z
  rcases hh with h|h
  all_goals refine ⟨by linarith, by linarith, ?_⟩
  all_goals intro h₀
  all_goals exact ⟨by linarith, by linarith, by linarith⟩

end GoldbachCollab.MajorBridge
end
