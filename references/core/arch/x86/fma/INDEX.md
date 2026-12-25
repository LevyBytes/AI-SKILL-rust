# FMA intrinsics

- Open when a product is added to a third operand in one fused step. [FMA: `a * b + c` with `_mm_fmadd_pd`, `_mm_fmadd_ps`, `_mm_fmadd_sd`, `_mm_fmadd_ss`, `_mm256_fmadd_pd` and `_mm256_fmadd_ps`](fmadd-pd-ps-sd-and-ss.md).
- Open when a third operand is subtracted from a fused product. [FMA: `a * b - c` with `_mm_fmsub_pd`, `_mm_fmsub_ps`, `_mm_fmsub_sd`, `_mm_fmsub_ss`, `_mm256_fmsub_pd` and `_mm256_fmsub_ps`](fmsub-pd-ps-sd-and-ss.md).
- Open when a fused product is subtracted from a third operand. [FMA: `-(a * b) + c` with `_mm_fnmadd_pd`, `_mm_fnmadd_ps`, `_mm_fnmadd_sd`, `_mm_fnmadd_ss`, `_mm256_fnmadd_pd` and `_mm256_fnmadd_ps`](fnmadd-pd-ps-sd-and-ss.md).
- Open when both the fused product and the third operand are negated. [FMA: `-(a * b) - c` with `_mm_fnmsub_pd`, `_mm_fnmsub_ps`, `_mm_fnmsub_sd`, `_mm_fnmsub_ss`, `_mm256_fnmsub_pd` and `_mm256_fnmsub_ps`](fnmsub-pd-ps-sd-and-ss.md).
- Open when neighbouring lanes alternately add and subtract the third operand of a fused product. [FMA: fused multiply with alternating add and subtract, `_mm_fmaddsub_pd`, `_mm_fmaddsub_ps`, `_mm256_fmaddsub_pd` and `_mm256_fmaddsub_ps`](fmaddsub-pd-and-ps.md).
- Open when neighbouring lanes alternately subtract and add the third operand, the opposite order of `fmaddsub`. [FMA: fused multiply with alternating subtract and add, `_mm_fmsubadd_pd`, `_mm_fmsubadd_ps`, `_mm256_fmsubadd_pd` and `_mm256_fmsubadd_ps`](fmsubadd-pd-and-ps.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
