# HVX 128-byte vector: float and qfloat arithmetic

- Open when summing half- or single-precision lanes into the same type, or halves into a pair of singles. [HVX 128-byte vector: `vadd` of `hf` and `sf` lanes (`Q6_Vhf_vadd_VhfVhf`, `Q6_Vsf_vadd_VsfVsf`)](vadd-hf-and-sf.md).
- Open when subtracting half- or single-precision lanes into the same type, or halves into a pair of singles. [HVX 128-byte vector: `vsub` of `hf` and `sf` lanes (`Q6_Vhf_vsub_VhfVhf`, `Q6_Vsf_vsub_VsfVsf`)](vsub-hf-and-sf.md).
- Open when multiplying half- or single-precision lanes, or adding half-precision products to `hf` or `sf` totals. [HVX 128-byte vector: `vmpy` and `vmpyacc` of `hf` and `sf` lanes (`Q6_Vhf_vmpy_VhfVhf`, `Q6_Vsf_vmpy_VsfVsf`, `Q6_Vhf_vmpyacc_VhfVhfVhf`)](vmpy-and-vmpyacc-hf-and-sf.md).
- Open when the sign of every `hf`, `sf` or `f8` lane should flip. [HVX 128-byte vector: negating floats with `vfneg`](vfneg.md).
- Open when keeping the larger or smaller of two `hf`, `sf` or `f8` lanes. [HVX 128-byte vector: float maximum and minimum with `vfmax` and `vfmin`](vfmax-and-vfmin.md).
- Open when `Vd32.w=vfmv(Vu32.w)` is wanted instead of the plain vector copy. [HVX 128-byte vector: moving a vector with `vfmv`](vfmv.md).
- Open when summing `qf16` or `qf32` lanes, or `hf` and `sf` lanes with a qfloat result. [HVX 128-byte vector: qfloat addition with `Q6_Vqf16_vadd_Vqf16Vqf16` and `Q6_Vqf32_vadd_Vqf32Vqf32`](vadd-qfloat.md).
- Open when taking differences of `qf16` or `qf32` lanes, or of `hf` and `sf` lanes with a qfloat result. [HVX 128-byte vector: qfloat subtraction with `Q6_Vqf16_vsub_Vqf16Vqf16` and `Q6_Vqf32_vsub_Vqf32Vqf32`](vsub-qfloat.md).
- Open when `hf` or `qf16` lanes are multiplied and the result stays 16 bits wide. [HVX 128-byte vector: `qf16` products with `Q6_Vqf16_vmpy_Vqf16Vqf16` and `Q6_Vqf16_vmpy_VhfVhf`](vmpy-to-half-qfloat.md).
- Open when `sf` or `qf32` lanes are multiplied, or products of `hf` or `qf16` lanes should widen into a vector pair. [HVX 128-byte vector: `qf32` products with `Q6_Vqf32_vmpy_VsfVsf` and `Q6_Wqf32_vmpy_VhfVhf`](vmpy-to-single-qfloat.md).
- Open when the `.x` part of a vector register is copied out to a plain vector or set from one, with a scalar as second operand. [HVX 128-byte vector: reading and writing the qfloat extension with `vgetqfext` and `vsetqfext`](vgetqfext-and-vsetqfext.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
