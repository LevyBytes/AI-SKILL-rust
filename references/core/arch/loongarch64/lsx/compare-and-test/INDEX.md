# LSX comparisons, masks and branch tests

- Open when a lane mask must mark where integers match another vector or a small constant. [LSX integer equality: `lsx_vseq` and `lsx_vseqi`](vseq-and-vseqi.md).
- Open when a lane mask must mark signed or unsigned integers below another vector or a constant. [LSX integer less-than: `lsx_vslt` and `lsx_vslti`](vslt-and-vslti.md).
- Open when a lane mask must mark signed or unsigned integers that do not exceed another vector or a constant. [LSX integer less-than-or-equal: `lsx_vsle` and `lsx_vslei`](vsle-and-vslei.md).
- Open when `f32` or `f64` lanes are compared under a `c` condition such as equal, less-than, ordered or unordered. [LSX quiet floating-point comparisons: `lsx_vfcmp_c*`](vfcmp-quiet-comparisons.md).
- Open when `f32` or `f64` lanes are compared under an `s` condition such as equal, less-than, ordered or unordered. [LSX signaling floating-point comparisons: `lsx_vfcmp_s*`](vfcmp-signaling-comparisons.md).
- Open when a mask must show which lanes are negative, or which bytes are non-negative or nonzero. [LSX lane masks from signs and zeros: `lsx_vmskltz`, `lsx_vmskgez_b` and `lsx_vmsknz_b`](vmskltz-vmskgez-and-vmsknz.md).
- Open when scalar code branches on whether the lanes, or the whole vector in the `_v` form, differ from zero. [LSX nonzero tests: `lsx_bnz_b`, `lsx_bnz_h`, `lsx_bnz_w`, `lsx_bnz_d` and `lsx_bnz_v`](bnz-nonzero-tests.md).
- Open when scalar code branches on whether lanes, or the whole vector in the `_v` form, equal zero. [LSX zero tests: `lsx_bz_b`, `lsx_bz_h`, `lsx_bz_w`, `lsx_bz_d` and `lsx_bz_v`](bz-zero-tests.md).
- Open when code calls `lsx_vfrstp` with a third vector, or its immediate form, and the operands are in question. [LSX `lsx_vfrstp` and `lsx_vfrstpi` on bytes and halfwords](vfrstp-and-vfrstpi.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
