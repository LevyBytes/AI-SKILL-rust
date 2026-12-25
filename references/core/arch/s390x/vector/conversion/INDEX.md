# s390x vector conversion, packing and unpacking

- Open when turning integer lanes into floats and back, or changing between `f32` and `f64`. [s390x number conversion: `vec_float`, `vec_double`, `vec_signed`, `vec_unsigned`, `vec_doublee` and `vec_floate`](integer-and-float-lanes.md).
- Open when feeding the neural network format of the processor, or reading IEEE half precision data. [s390x 16-bit float formats: `vec_extend_to_fp32_hi`, `vec_extend_to_fp32_lo`, `vec_round_from_fp32`, `vec_convert_to_fp16` and `vec_convert_from_fp16`](internal-sixteen-bit-floats.md).
- Open when narrowing two vectors into one with truncation or saturation, or widening integers. [s390x lane width: `vec_pack`, `vec_packs`, `vec_packsu`, `vec_unpackh`, `vec_unpackl` and `vec_extend_s64`](pack-unpack-and-sign-extend.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
