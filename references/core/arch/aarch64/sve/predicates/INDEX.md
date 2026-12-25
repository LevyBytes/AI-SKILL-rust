# SVE: creating, testing and combining predicates

- Open when SVE code needs every lane active, the lanes that an `svpattern` selects, or none. [SVE: all-true, patterned and all-false predicates with `svptrue`, `svptrue_pat` and `svpfalse_b`](svptrue-svptrue-pat-svpfalse.md).
- Open when SVE code handles a loop tail by activating the lanes whose index stays under the end, from `i32`, `i64`, `u32` or `u64` counters. [SVE: loop predicates below a limit with `svwhilelt`](svwhilelt.md).
- Open when SVE code activates the lanes whose index does not pass an inclusive end, from `i32`, `i64`, `u32` or `u64` counters. [SVE: loop predicates up to and including a limit with `svwhilele`](svwhilele.md).
- Open when SVE code branches on whether any, the first or the last active lane is true. [SVE: testing a predicate with `svptest_any`, `svptest_first` and `svptest_last`](svptest-any-svptest-first-svptest-last.md).
- Open when SVE code visits the active lanes one at a time, as in a serialized loop. [SVE: stepping through active lanes with `svpfirst_b` and `svpnext`](svpfirst-svpnext.md).
- Open when SVE code vectorizes a loop with an early exit and must stop at or before the first true lane, carrying the break into the next vector. [SVE: ending a predicate at a condition with `svbrka_b`, `svbrkb_b`, `svbrkn_b`, `svbrkpa_b` and `svbrkpb_b`](svbrka-svbrkb-svbrkn-svbrkpa-svbrkpb.md).
- Open when SVE code narrows one `svbool_t` by another, or removes the lanes of a second one. [SVE: AND, NAND and AND NOT of predicates with `svand_b_z`, `svnand_b_z` and `svbic_b_z`](svand-b-svnand-b-svbic-b.md).
- Open when SVE code merges the lanes of two `svbool_t` values, or finds lanes that neither one has. [SVE: OR, NOR and OR NOT of predicates with `svorr_b_z`, `svnor_b_z` and `svorn_b_z`](svorr-b-svnor-b-svorn-b.md).
- Open when SVE code finds the lanes on which two `svbool_t` values differ, or flips one of them. [SVE: exclusive OR and inversion of predicates with `sveor_b_z` and `svnot_b_z`](sveor-b-svnot-b.md).
- Open when SVE code picks each lane from one of two `svbool_t` values, or copies one and zeroes the inactive lanes. [SVE: selecting and moving predicates with `svsel_b` and `svmov_b_z`](svsel-b-svmov-b.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
