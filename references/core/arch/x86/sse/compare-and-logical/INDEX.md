# SSE compares and bitwise logic

- Open when a lane mask should mark `f32` lanes that are equal or not equal. [SSE: equality compares `_mm_cmpeq_ps`, `_mm_cmpeq_ss`, `_mm_cmpneq_ps` and `_mm_cmpneq_ss`](cmpeq-and-cmpneq-ps-and-ss.md).
- Open when a lane mask should mark `f32` lanes of `a` that are below, or at most, those of `b`. [SSE: less-than compares `_mm_cmplt_ps`, `_mm_cmplt_ss`, `_mm_cmple_ps` and `_mm_cmple_ss`](cmplt-and-cmple-ps-and-ss.md).
- Open when a lane mask should mark `f32` lanes of `a` that are above, or at least, those of `b`. [SSE: greater-than compares `_mm_cmpgt_ps`, `_mm_cmpgt_ss`, `_mm_cmpge_ps` and `_mm_cmpge_ss`](cmpgt-and-cmpge-ps-and-ss.md).
- Open when a lane mask should mark `f32` lanes where a less-than or less-or-equal test fails. [SSE: not-less-than compares `_mm_cmpnlt_ps`, `_mm_cmpnlt_ss`, `_mm_cmpnle_ps` and `_mm_cmpnle_ss`](cmpnlt-and-cmpnle-ps-and-ss.md).
- Open when a lane mask should mark `f32` lanes where a greater-than or greater-or-equal test fails. [SSE: not-greater-than compares `_mm_cmpngt_ps`, `_mm_cmpngt_ss`, `_mm_cmpnge_ps` and `_mm_cmpnge_ss`](cmpngt-and-cmpnge-ps-and-ss.md).
- Open when a lane mask should mark lanes where either `f32` input is not a number, or where neither is. [SSE: `NaN` tests `_mm_cmpord_ps`, `_mm_cmpord_ss`, `_mm_cmpunord_ps` and `_mm_cmpunord_ss`](cmpord-and-cmpunord-ps-and-ss.md).
- Open when the lowest `f32` lanes decide a branch in ordinary Rust code. [SSE: scalar compares that return `0` or `1`, `_mm_comieq_ss`, `_mm_comilt_ss`, `_mm_comile_ss`, `_mm_comigt_ss`, `_mm_comige_ss` and `_mm_comineq_ss`](comi-ss.md).
- Open when testing the lowest `f32` lanes for equal or not equal without signalling an exception on a quiet `NaN`. [SSE: quiet scalar equality `_mm_ucomieq_ss` and `_mm_ucomineq_ss`](ucomieq-ss-and-ucomineq-ss.md).
- Open when ordering the lowest `f32` lanes without signalling an exception on a quiet `NaN`. [SSE: quiet scalar ordering `_mm_ucomilt_ss`, `_mm_ucomile_ss`, `_mm_ucomigt_ss` and `_mm_ucomige_ss`](ucomilt-ucomile-ucomigt-and-ucomige-ss.md).
- Open when a comparison result becomes four bits that a branch can test. [SSE: sign bits as an integer mask with `_mm_movemask_ps`](movemask-ps.md).
- Open when applying a comparison mask to a `__m128`, or when clearing or flipping its sign bits. [SSE: bitwise `_mm_and_ps`, `_mm_andnot_ps`, `_mm_or_ps` and `_mm_xor_ps`](and-andnot-or-and-xor-ps.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
