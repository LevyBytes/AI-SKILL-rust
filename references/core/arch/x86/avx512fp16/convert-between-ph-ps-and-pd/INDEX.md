# AVX-512 FP16: half precision to and from `f32` and `f64`

- Open when packed `f16` elements are widened to `f32` in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512 FP16: `cvtxph_ps`, half precision to `f32`](cvtxph-ps.md).
- Open when packed `f16` elements are widened to `f64` in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512 FP16: `cvtph_pd`, half precision to `f64`](cvtph-pd.md).
- Open when only the lowest `f16` element is widened to `f32`. [AVX-512 FP16: `cvtsh_ss` and `cvt_roundsh_ss`, scalar half precision to `f32`](cvtsh-ss-and-cvt-roundsh-ss.md).
- Open when only the lowest `f16` element is widened to `f64`. [AVX-512 FP16: `cvtsh_sd` and `cvt_roundsh_sd`, scalar half precision to `f64`](cvtsh-sd-and-cvt-roundsh-sd.md).
- Open when packed `f32` elements are narrowed to `f16`, in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512 FP16: `cvtxps_ph`, `f32` to half precision](cvtxps-ph.md).
- Open when packed `f64` elements are narrowed to `f16`, in 128-, 256- or 512-bit vectors, with or without a mask. [AVX-512 FP16: `cvtpd_ph`, `f64` to half precision](cvtpd-ph.md).
- Open when only the lowest `f32` or `f64` element is narrowed to `f16`. [AVX-512 FP16: `cvtss_sh` and `cvtsd_sh`, scalar `f32` or `f64` to half precision](cvtss-sh-and-cvtsd-sh.md).
- Open when `f16` elements are widened to a 512-bit `f32` or `f64` vector with floating-point exceptions suppressed. [AVX-512 FP16: `cvtx_roundph_ps` and `cvt_roundph_pd`, 512-bit widening with exception control](cvtx-roundph-ps-and-cvt-roundph-pd.md).
- Open when a 512-bit `f32` vector is narrowed to `f16` with a rounding mode of its own. [AVX-512 FP16: `cvtx_roundps_ph`, `f32` to half precision with explicit rounding](cvtx-roundps-ph.md).
- Open when a 512-bit `f64` vector is narrowed to `f16` with a rounding mode of its own. [AVX-512 FP16: `cvt_roundpd_ph`, `f64` to half precision with explicit rounding](cvt-roundpd-ph.md).
- Open when the lowest `f32` element is narrowed to `f16` with a rounding mode of its own. [AVX-512 FP16: `cvt_roundss_sh`, scalar `f32` to half precision with explicit rounding](cvt-roundss-sh.md).
- Open when the lowest `f64` element is narrowed to `f16` with a rounding mode of its own. [AVX-512 FP16: `cvt_roundsd_sh`, scalar `f64` to half precision with explicit rounding](cvt-roundsd-sh.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
