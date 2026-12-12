import InnerDivisor

/-! Note 295. The level after the two divisor sums and the inequalities used in the
two ranges of the smooth factor. All logarithmic coordinates are real numbers. -/
namespace GoldbachCollab.MajorBridge

theorem selberg_level_iff {s r a dₐ d₀ v C : ℕ}
    (hs : 0 < s) (hc : a.Coprime s) (ha : dₐ ∣ a) (hv : v ∣ a)
    (hr : (dₐ*d₀*v).Coprime r) :
    (s ∣ dₐ*d₀*v*C ∧ (dₐ*d₀*v*C).Coprime r) ↔
    (s / s.gcd d₀ ∣ C ∧ C.Coprime r) := by
  have h1 : s.Coprime (dₐ*v) :=
    ((hc.of_dvd_left ha).mul_left (hc.of_dvd_left hv)).symm
  rw [Nat.coprime_mul_iff_left, and_iff_right hr]
  rw [show dₐ*d₀*v*C = (dₐ*v)*(d₀*C) by ring,h1.dvd_mul_left,(inner_factor (e:=d₀) (k:=C) hs).1]

theorem selberg_products {a d dₐ d₀ v b j m n u w : ℕ}
    (ha : a=dₐ*v*b) (hd : d=dₐ*d₀) (hm : m=d*u) (hn : n=d₀*w) (hj : u*w=v*j) :
    a*n*m = (d*v)^2 * (b*j) := by
  calc
    a*n*m = dₐ*v*b*d₀*d*(u*w) := by rw [ha,hm,hn]; ring
    _ = _ := by rw [hj,hd]; ring

theorem selberg_rel_length {κ d d₀ v : ℕ} (hk : κ ∣ d₀) (hv : 0 < v) (hd : 0 < d)
    (hd₀ : 0 < d₀) : κ ≤ d*d₀*v := by
  exact (Nat.le_of_dvd hd₀ hk).trans
    ((Nat.le_mul_of_pos_left _ hd).trans (Nat.le_mul_of_pos_right _ hv))

-- e is in the common modulus for small t.
theorem selberg_outer {a b e t : ℝ}
    (ha : (199/1000) ≤ a) (ha' : a ≤ (201/1000))
    (hb : (479/1000) ≤ b) (hb' : b ≤ (481/1000))
    (he : (59/1000) ≤ e) (he' : e ≤ (61/1000)) (ht : 0 ≤ t) (ht' : t ≤ (120/1000)) :
    e+t-a ≤ -(18/1000) ∧ a+b+e-1 ≤ -(257/1000) ∧
    a+2*b+e-t-1 ≥ (96/1000) ∧ b-t ≥ (359/1000) ∧
    -1+3*a+e+t+max 0 (1/2-2*a)+max 0 (a+2*(b-t)-1) ≤ -(75/1000) := by
  refine ⟨by linarith,by linarith,by linarith,by linarith,?_⟩
  rw [max_eq_right (show 0 ≤ 1/2-2*a by linarith)]
  rcases le_total (a+2*(b-t)-1) 0 with h|h
  · rw [max_eq_left h]; linarith
  · rw [max_eq_right h]; linarith

-- e is left inside the first square for large t.
theorem selberg_inner {a b e t : ℝ}
    (ha : (199/1000) ≤ a) (ha' : a ≤ (201/1000))
    (hb : (479/1000) ≤ b) (hb' : b ≤ (481/1000))
    (he : (59/1000) ≤ e) (he' : e ≤ (61/1000))
    (ht : (120/1000) ≤ t) (ht' : t ≤ (149/1000)) :
    t-a ≤ -(50/1000) ∧ a+b+2*e-1 ≤ -(196/1000) ∧
    a+2*(b+e)-t-1 ≥ (126/1000) ∧ b-t ≥ (330/1000) ∧
    1/2-2*(a+e) ≤ -(16/1000) ∧ a+e+2*(b-t)-1 ≤ -(16/1000) ∧
    -1+3*a+4*e+t+max 0 (1/2-2*(a+e))+max 0 (a+e+2*(b-t)-1) ≤ -(4/1000) := by
  refine ⟨by linarith,by linarith,by linarith,by linarith,by linarith,by linarith,?_⟩
  rw [max_eq_left (show 1/2-2*(a+e) ≤ 0 by linarith),
    max_eq_left (show a+e+2*(b-t)-1 ≤ 0 by linarith)]
  linarith

theorem selberg_complement {b t : ℝ} (hb : (479/1000) ≤ b) (hb' : b ≤ (481/1000))
    (ht : (241/1000) ≤ t) (ht' : t ≤ (298/1000)) :
    (149/1000) ≤ b-t ∧ b-t ≤ (241/1000) := by
  constructor <;> linarith

theorem selberg_third {ν w y z b e s : ℝ}
    (hb : (479/1000) ≤ b) (hb' : b ≤ (481/1000)) (he : (59/1000) ≤ e) (he' : e ≤ (61/1000))
    (hw : (647/1000) ≤ w) (hw' : w ≤ (667/1000))
    (hy : y ≤ z) (hz : z ≤ (344/1000)) (hyz : w = y+z)
    (hl : (9999/10000) ≤ ν+w) (hu : ν+w ≤ 1)
    (hs : (149/1000) ≤ s) (hs' : s ≤ (241/1000)) :
    (s ≤ (179/1000) → WindowCosts (b+e) ν (s+e)) ∧
    ((179/1000) ≤ s → s ≤ (210/1000) → WindowCosts (b+e) (y+e) s) ∧
    ((210/1000) ≤ s → WindowCosts (b+e) ν s) := by
  have hq : (538/1000) ≤ b+e := by linarith
  have hq' : b+e ≤ (542/1000) := by linarith
  refine ⟨fun _ => ?_, fun _ _ => ?_, fun _ => ?_⟩
  all_goals apply window_costs hq hq' <;> linarith

theorem selberg_middle {ν w z b e s : ℝ}
    (hb : (479/1000) ≤ b) (hb' : b ≤ (481/1000)) (he : (59/1000) ≤ e) (he' : e ≤ (61/1000))
    (hw : (583/1000) ≤ w) (hw' : w ≤ (606/1000))
    (hz : (316/1000) ≤ z) (hz' : z ≤ (3355/10000))
    (hl : (9999/10000) ≤ ν+w) (hu : ν+w ≤ 1)
    (hs : (149/1000) ≤ s) (hs' : s ≤ (241/1000)) :
    WindowCosts (b+e)
      (if s ≤ b-z+(2/10000) then ν else if s ≤ b+e-z+(2/10000) then z+e else z) s :=
  window_switch hb hb' he he' hz (by linarith) (by linarith) (by linarith) hs'
    (by linarith) (by linarith) (by linarith)

end GoldbachCollab.MajorBridge
