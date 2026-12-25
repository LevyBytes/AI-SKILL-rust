# AVX-512 FP16 conversions between `f16` and 64-bit integers

- Open when a half-precision value becomes an integer, with or without a rounding argument. [AVX-512 FP16: `f16` to a 64-bit integer with `_mm_cvtsh_i64`, `_mm_cvtsh_u64`, `_mm_cvt_roundsh_i64` and `_mm_cvt_roundsh_u64`](cvtsh-and-cvt-roundsh-to-i64-and-u64.md).
- Open when the fraction of a half-precision value is dropped, with or without exception suppression. [AVX-512 FP16: truncating `f16` with `_mm_cvttsh_i64`, `_mm_cvttsh_u64`, `_mm_cvtt_roundsh_i64` and `_mm_cvtt_roundsh_u64`](cvttsh-and-cvtt-roundsh-to-i64-and-u64.md).
- Open when an `i64` or `u64` enters the lowest half-precision lane, with an optional rounding mode. [AVX-512 FP16: a 64-bit integer to `f16` with `_mm_cvti64_sh`, `_mm_cvtu64_sh`, `_mm_cvt_roundi64_sh` and `_mm_cvt_roundu64_sh`](cvti64-and-cvtu64-to-sh.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
