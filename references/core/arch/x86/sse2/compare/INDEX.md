# SSE2 compares

- Open when searching for a byte or value, or marking matching lanes of two `__m128i` vectors. [SSE2: integer equality with `_mm_cmpeq_epi8`, `_mm_cmpeq_epi16` and `_mm_cmpeq_epi32`](cmpeq-epi8-to-epi32.md).
- Open when marking lanes of `a` that exceed those of `b`. [SSE2: integer greater-than with `_mm_cmpgt_epi8`, `_mm_cmpgt_epi16` and `_mm_cmpgt_epi32`](cmpgt-epi8-to-epi32.md).
- Open when marking lanes of `a` that are below those of `b`. [SSE2: integer less-than with `_mm_cmplt_epi8`, `_mm_cmplt_epi16` and `_mm_cmplt_epi32`](cmplt-epi8-to-epi32.md).
- Open when a lane mask should mark doubles that are equal or not equal. [SSE2: `f64` equality compares `_mm_cmpeq_pd`, `_mm_cmpeq_sd`, `_mm_cmpneq_pd` and `_mm_cmpneq_sd`](cmpeq-and-cmpneq-pd-and-sd.md).
- Open when a lane mask should mark doubles of `a` that are below, or at most, those of `b`. [SSE2: `f64` less-than compares `_mm_cmplt_pd`, `_mm_cmplt_sd`, `_mm_cmple_pd` and `_mm_cmple_sd`](cmplt-and-cmple-pd-and-sd.md).
- Open when a lane mask should mark doubles of `a` that are above, or at least, those of `b`. [SSE2: `f64` greater-than compares `_mm_cmpgt_pd`, `_mm_cmpgt_sd`, `_mm_cmpge_pd` and `_mm_cmpge_sd`](cmpgt-and-cmpge-pd-and-sd.md).
- Open when a lane mask should mark doubles where a less-than or less-or-equal test fails. [SSE2: `f64` not-less-than compares `_mm_cmpnlt_pd`, `_mm_cmpnlt_sd`, `_mm_cmpnle_pd` and `_mm_cmpnle_sd`](cmpnlt-and-cmpnle-pd-and-sd.md).
- Open when a lane mask should mark doubles where a greater-than or greater-or-equal test fails. [SSE2: `f64` not-greater-than compares `_mm_cmpngt_pd`, `_mm_cmpngt_sd`, `_mm_cmpnge_pd` and `_mm_cmpnge_sd`](cmpngt-and-cmpnge-pd-and-sd.md).
- Open when a lane mask should mark lanes where either `f64` input is not a number, or where neither is. [SSE2: `NaN` tests `_mm_cmpord_pd`, `_mm_cmpord_sd`, `_mm_cmpunord_pd` and `_mm_cmpunord_sd`](cmpord-and-cmpunord-pd-and-sd.md).
- Open when the lower `f64` lanes decide a branch in ordinary Rust code, or when code calls one of these names. [SSE2: scalar compares that return an `i32`, `_mm_comieq_sd`, `_mm_comilt_sd`, `_mm_comile_sd`, `_mm_comigt_sd`, `_mm_comige_sd` and `_mm_comineq_sd`](comi-sd.md).
- Open when code calls a `ucomi` name for the lower `f64` lanes; each is described like the `comi` form of the same comparison. [SSE2: scalar compares in the `ucomi` form, `_mm_ucomieq_sd`, `_mm_ucomilt_sd`, `_mm_ucomile_sd`, `_mm_ucomigt_sd`, `_mm_ucomige_sd` and `_mm_ucomineq_sd`](ucomi-sd.md).
- Open when a comparison result becomes bits that a branch or `trailing_zeros` can use. [SSE2: sign bits as an integer mask with `_mm_movemask_epi8` and `_mm_movemask_pd`](movemask-epi8-and-movemask-pd.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
