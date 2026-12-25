# AVX-512F conversions between floats and 64-bit integers

- Open when no rounding argument is needed, for signed or unsigned results. [AVX-512F: lowest float to a 64-bit integer with `_mm_cvtsd_i64`, `_mm_cvtss_i64`, `_mm_cvtsd_u64` and `_mm_cvtss_u64`](cvtsd-and-cvtss-to-i64-and-u64.md).
- Open when the fraction is dropped on the way to `i64` or `u64`. [AVX-512F: truncating the lowest float with `_mm_cvttsd_i64`, `_mm_cvttss_i64`, `_mm_cvttsd_u64` and `_mm_cvttss_u64`](cvttsd-and-cvttss-to-i64-and-u64.md).
- Open when a double is rounded by an explicit mode and exceptions are suppressed. [AVX-512F: `f64` to a 64-bit integer with a rounding argument, `_mm_cvt_roundsd_si64`, `_mm_cvt_roundsd_i64` and `_mm_cvt_roundsd_u64`](cvt-roundsd-to-i64-and-u64.md).
- Open when a single-precision value is rounded by an explicit mode and exceptions are suppressed. [AVX-512F: `f32` to a 64-bit integer with a rounding argument, `_mm_cvt_roundss_si64`, `_mm_cvt_roundss_i64` and `_mm_cvt_roundss_u64`](cvt-roundss-to-i64-and-u64.md).
- Open when the fraction is dropped and floating-point exceptions must be suppressed. [AVX-512F: truncating with an `SAE` argument, `_mm_cvtt_roundsd_si64`, `_mm_cvtt_roundsd_i64`, `_mm_cvtt_roundsd_u64`, `_mm_cvtt_roundss_si64`, `_mm_cvtt_roundss_i64` and `_mm_cvtt_roundss_u64`](cvtt-roundsd-and-roundss-to-i64-and-u64.md).
- Open when an `i64` or `u64` enters lane zero without a rounding argument. [AVX-512F: a 64-bit integer to the lowest float with `_mm_cvti64_sd`, `_mm_cvti64_ss`, `_mm_cvtu64_sd` and `_mm_cvtu64_ss`](cvti64-and-cvtu64-to-sd-and-ss.md).
- Open when a signed integer is converted and the direction of rounding matters. [AVX-512F: `i64` to a float with a rounding argument, `_mm_cvt_roundi64_sd`, `_mm_cvt_roundsi64_sd`, `_mm_cvt_roundi64_ss` and `_mm_cvt_roundsi64_ss`](cvt-roundi64-and-roundsi64-to-sd-and-ss.md).
- Open when an unsigned integer is converted and the direction of rounding matters. [AVX-512F: `u64` to a float with a rounding argument, `_mm_cvt_roundu64_sd` and `_mm_cvt_roundu64_ss`](cvt-roundu64-to-sd-and-ss.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
