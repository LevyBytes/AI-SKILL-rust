# AVX conversions

- Open when integer lanes become `f64` or `f32` in a 256-bit vector. [AVX: packed `i32` to floats with `_mm256_cvtepi32_pd` and `_mm256_cvtepi32_ps`](cvtepi32-pd-and-cvtepi32-ps.md).
- Open when four floating-point lanes change precision. [AVX: between `f32` and `f64` with `_mm256_cvtpd_ps` and `_mm256_cvtps_pd`](cvtpd-ps-and-cvtps-pd.md).
- Open when 256-bit float lanes become integers, and fractions may have to be dropped. [AVX: packed floats to `i32` with `_mm256_cvtps_epi32` and `_mm256_cvtpd_epi32`, and with truncation `_mm256_cvttps_epi32` and `_mm256_cvttpd_epi32`](cvtps-cvtpd-cvttps-and-cvttpd-epi32.md).
- Open when a finished 256-bit computation returns lane zero as a scalar. [AVX: reading the first element with `_mm256_cvtsd_f64`, `_mm256_cvtss_f32` and `_mm256_cvtsi256_si32`](cvtsd-f64-cvtss-f32-and-cvtsi256-si32.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
