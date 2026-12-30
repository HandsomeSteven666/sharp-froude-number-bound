import SecondWeightedSparseQ256First4380
import SecondWeightedSparseQ256Next4_380
import SecondWeightedSparseQ256Next8_380
import SecondWeightedSparseQ256Next12_380
namespace Froude.RawSecondCandidate
open Froude.RawFirstCandidate
noncomputable section
set_option maxRecDepth 100000
set_option maxHeartbeats 0
theorem weightedSparseQ256All381 (q:Fin 16):weightedSparseBlock256379 (85+q.val)=weightedSparseQ256Table380 q:=by
 fin_cases q
 · exact weightedSparseQ256_0_380
 · exact weightedSparseQ256_1_380
 · exact weightedSparseQ256_2_380
 · exact weightedSparseQ256_3_380
 · exact weightedSparseQ256_4_380
 · exact weightedSparseQ256_5_380
 · exact weightedSparseQ256_6_380
 · exact weightedSparseQ256_7_380
 · exact weightedSparseQ256_8_380
 · exact weightedSparseQ256_9_380
 · exact weightedSparseQ256_10_380
 · exact weightedSparseQ256_11_380
 · exact weightedSparseQ256_12_380
 · exact weightedSparseQ256_13_380
 · exact weightedSparseQ256_14_380
 · exact weightedSparseQ256_15_380
#print axioms weightedSparseQ256All381
end
end Froude.RawSecondCandidate
