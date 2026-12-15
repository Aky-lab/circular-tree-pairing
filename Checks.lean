import Std
set_option autoImplicit false
namespace Circular

def fold (n x : Nat) := min x (2*n+1-x)
def phi (n i j : Nat) := (j-i, fold n (i+j))
def twice (n i : Nat) := fold n (2*i)

/-- Phi permutes the sorted pairs. The formula for its square
uses no primality assumption. -/
theorem endpoints (n i j : Nat) (a : 1 ≤ i) (b : i < j) (c : j ≤ n) :
    1 ≤ (phi n i j).1 ∧ (phi n i j).1 < (phi n i j).2 ∧
    (phi n i j).2 ≤ n := by
  simp only [phi, fold]
  omega

theorem square (n i j : Nat) (a : 1 ≤ i) (b : i < j) (c : j ≤ n) :
    phi n (phi n i j).1 (phi n i j).2 =
    (min (twice n i) (twice n j), max (twice n i) (twice n j)) := by
  simp only [phi, twice, fold, Prod.mk.injEq]
  omega

theorem twice_injective (n i j : Nat) (b : i ≤ n)
    (d : j ≤ n) (eq : twice n i = twice n j) : i = j := by
  unfold twice fold at eq
  omega

theorem end_segment (a b n i j : Nat) (hi : 1 ≤ i) (ia : i ≤ a)
    (jb : j < b) (disjoint : a+b ≤ n) :
    n-(phi n i (n-j)).1 = i+j ∧
    n-(phi n i (n-j)).2 = max (j-i) (i-j-1) ∧
    n-(phi n i (n-j)).2 < i+j ∧ i+j < a+b ∧
    (i+j+1 = a+b ↔ i = a ∧ j+1 = b) := by
  simp only [phi, fold]
  omega

/-- Every positive depth has an incoming edge from a smaller one. -/
theorem all_depths (a b t : Nat) (ha : 1 ≤ a) (hb : 1 ≤ b)
    (ht : 1 ≤ t) (top : t < a+b) :
    ∃ i j : Nat, 1 ≤ i ∧ i ≤ a ∧ j < b ∧ i+j=t := by
  exact ⟨min t a,t-min t a,by omega⟩

theorem rank_budget (s k f r : Nat) (forest : k+f ≤ s)
    (test : f+k ≤ r+1) : (s-k-f)+(r-f) ≥ s-1-f := by omega

/-- Once a full star is prescribed, missing one unit of rank
requires a tight rectangle and zero gain from the extra edge. -/
theorem star_obstruction (s r gain : Nat) (base : s ≤ r+1) :
    r+gain < s ↔ r+1=s ∧ gain=0 := by omega

/-- The projective quartic cannot have four simple roots if the
residue sum is -2r modulo 2n+1. -/
theorem residue (n r count : Nat) (h : r+4 ≤ n)
    (lo : 1 ≤ count) (hi : count ≤ 4) :
    (count+2*r) % (2*n+1) ≠ 0 := by
  rw [Nat.mod_eq_of_lt (by omega)]
  omega

#print axioms endpoints
#print axioms square
#print axioms twice_injective
#print axioms end_segment
#print axioms all_depths
#print axioms rank_budget
#print axioms star_obstruction
#print axioms residue

/- Merge two component names for each image edge. A merge of two
different names increases the forest rank by one. The omitted vertex
and c parameterize all normalized 2 by 3 rectangles at p=13. -/
def merge (st : List Nat × Nat) (e : Nat × Nat) : List Nat × Nat :=
  let x := st.1[e.1]!
  let y := st.1[e.2]!
  if x == y then st else (st.1.map (fun k => if k == y then x else k), st.2+1)

def smallCases : List (Nat × List Nat) :=
  let ranks := [2,3,4,5,6]
  ranks.flatMap fun c =>
    (ranks.erase c).reverse.filterMap fun miss =>
      let bs := (ranks.erase c).erase miss
      let es := [1,c].flatMap fun i => bs.map fun j => phi 6 (min i j) (max i j)
      let r := (es.foldl merge ([0,1,2,3,4,5,6],0)).2
      if r == 4 then some (c,bs) else none

set_option maxRecDepth 8192 in
theorem small_table : smallCases =
    [(2,[4,5,6]),(3,[2,4,6]),(4,[2,3,5]),(6,[2,3,4])] := by decide

#print axioms small_table
end Circular
