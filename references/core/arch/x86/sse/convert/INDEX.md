# SSE conversions between `f32` and `i32`

- Open when the first lane becomes an integer and the rounding, or the result for values out of range, matters. [SSE: lowest float to `i32`, rounding with `_mm_cvtss_si32` and `_mm_cvt_ss2si`, truncating with `_mm_cvttss_si32` and `_mm_cvtt_ss2si`](cvtss-si32-and-cvttss-si32.md).
- Open when an integer is converted into the first lane while the other lanes stay. [SSE: `i32` to the lowest float with `_mm_cvtsi32_ss` and `_mm_cvt_si2ss`](cvtsi32-ss-and-cvt-si2ss.md).
- Open when a finished computation returns its first lane as a scalar. [SSE: reading the lowest float with `_mm_cvtss_f32`](cvtss-f32.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
