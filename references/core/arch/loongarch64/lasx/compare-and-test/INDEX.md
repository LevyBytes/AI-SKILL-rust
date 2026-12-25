# LASX comparisons, masks and branch tests

- Open when a lane mask must mark where integers match another vector or a small constant. [LASX integer equality: `lasx_xvseq` and `lasx_xvseqi`](xvseq-and-xvseqi.md).
- Open when a lane mask must mark signed or unsigned integers below another vector or a constant. [LASX integer less-than: `lasx_xvslt` and `lasx_xvslti`](xvslt-and-xvslti.md).
- Open when a lane mask must mark signed or unsigned integers that do not exceed another vector or a constant. [LASX integer less-than-or-equal: `lasx_xvsle` and `lasx_xvslei`](xvsle-and-xvslei.md).
- Open when `f32` or `f64` lanes are compared under a `c` condition such as equal, less-than, ordered or unordered. [LASX quiet floating-point comparisons: `lasx_xvfcmp_c*`](xvfcmp-quiet-comparisons.md).
- Open when `f32` or `f64` lanes are compared under an `s` condition such as equal, less-than, ordered or unordered. [LASX signaling floating-point comparisons: `lasx_xvfcmp_s*`](xvfcmp-signaling-comparisons.md).
- Open when a mask must show which lanes are negative, or which bytes are non-negative or nonzero. [LASX lane masks from signs and zeros: `lasx_xvmskltz`, `lasx_xvmskgez_b` and `lasx_xvmsknz_b`](xvmskltz-xvmskgez-and-xvmsknz.md).
- Open when scalar code branches on whether the lanes, or the whole vector in the `_v` form, differ from zero. [LASX nonzero tests: `lasx_xbnz_b`, `lasx_xbnz_h`, `lasx_xbnz_w`, `lasx_xbnz_d` and `lasx_xbnz_v`](xbnz-nonzero-tests.md).
- Open when scalar code branches on whether lanes, or the whole vector in the `_v` form, equal zero. [LASX zero tests: `lasx_xbz_b`, `lasx_xbz_h`, `lasx_xbz_w`, `lasx_xbz_d` and `lasx_xbz_v`](xbz-zero-tests.md).
- Open when code calls `lasx_xvfrstp` with a third vector, or its immediate form, and the operands are in question. [LASX `lasx_xvfrstp` and `lasx_xvfrstpi` on bytes and halfwords](xvfrstp-and-xvfrstpi.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
