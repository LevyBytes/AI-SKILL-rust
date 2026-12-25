# SSE2 conversions

- Open when integer lanes become `f32`, or the lower two become `f64`. [SSE2: packed `i32` to floats with `_mm_cvtepi32_ps` and `_mm_cvtepi32_pd`](cvtepi32-ps-and-cvtepi32-pd.md).
- Open when `f32` or `f64` lanes become integers, and fractions may have to be dropped. [SSE2: packed floats to `i32` with `_mm_cvtps_epi32` and `_mm_cvtpd_epi32`, and with truncation `_mm_cvttps_epi32` and `_mm_cvttpd_epi32`](cvtps-cvtpd-cvttps-and-cvttpd-epi32.md).
- Open when only the lower double is converted to an integer, with or without truncation, or is set from one. [SSE2: scalar `f64` and `i32` with `_mm_cvtsd_si32`, `_mm_cvttsd_si32` and `_mm_cvtsi32_sd`](cvtsd-si32-cvttsd-si32-and-cvtsi32-sd.md).
- Open when floating-point lanes change precision, packed or lowest lane only. [SSE2: between `f32` and `f64` with `_mm_cvtps_pd`, `_mm_cvtpd_ps`, `_mm_cvtss_sd` and `_mm_cvtsd_ss`](cvtps-pd-cvtpd-ps-cvtss-sd-and-cvtsd-ss.md).
- Open when a scalar enters or leaves lane zero without changing its value. [SSE2: moving the lowest element with `_mm_cvtsi32_si128`, `_mm_cvtsi128_si32` and `_mm_cvtsd_f64`](cvtsi32-si128-cvtsi128-si32-and-cvtsd-f64.md).
- Open when two vectors of wide integers become one vector of half as wide lanes. [SSE2: narrowing with saturation, `_mm_packs_epi16`, `_mm_packs_epi32` and `_mm_packus_epi16`](packs-and-packus.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
