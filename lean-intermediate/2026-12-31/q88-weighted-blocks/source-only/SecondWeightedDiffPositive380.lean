import SecondWeightedSparseAll379
import SecondSparseQBlock0379
namespace Froude.RawSecondCandidate
open Froude.RawFirstCandidate
open scoped BigOperators
noncomputable section
set_option maxRecDepth 100000
set_option maxHeartbeats 0
theorem fastWeightedDiffPositive380(A:Fin 6→ℤ)(i:ℤ)(j:Nat)
 (h1 : 0 ≤ i + 7150 - (j:ℤ)) (h2 : 0 ≤ -i + 7150 - (j:ℤ)):
 fastWeightedDiffValue379 A i j=
 let p:Nat:=(i+7150-(j:ℤ)).toNat
 let m:Nat:=(-i+7150-(j:ℤ)).toNat
 let v:=fastUniformRow378
 sixLeftTriple379 A (v p 0-v m 0) (v p 1-v m 1) (v p 2-v m 2)+
 sixRightTriple379 A (v (p+1) 0-v (m+1) 0) (v (p+1) 1-v (m+1) 1) (v (p+1) 2-v (m+1) 2):=by
 simp only [fastWeightedDiffValue379,fastWeightedSix379,if_pos h1,if_pos h2,sixLeftTriple379,sixRightTriple379]
 ring
#print axioms fastWeightedDiffPositive380
end
end Froude.RawSecondCandidate
