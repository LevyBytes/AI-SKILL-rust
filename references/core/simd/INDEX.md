# `core::simd` module: portable SIMD

- Open when starting with portable SIMD, or finding out which submodule holds the number and comparison traits. [`core::simd` module, with `core::simd::num` and `core::simd::cmp`](simd-module-with-num-and-cmp.md).
- Open when one glob import should bring in `Simd`, `Mask`, the aliases and the SIMD traits. [`core::simd::prelude` module](prelude-module.md).
- Open when working with `Simd`, a SIMD vector with the shape of `[T; N]` but the operations of `T`. [`std::simd::Simd` struct](simd-struct/INDEX.md).
- Open when a fixed-size SIMD vector alias such as `f32x4` or `u8x16` is named or chosen. [`core::simd` vector types by element type](vector-types/INDEX.md).
- Open when lanes are marked true or false, as the result of a comparison or to select other lanes. [`std::simd::Mask` struct, with its methods](mask-struct/INDEX.md).
- Open when a SIMD mask alias such as `mask32x4` is named or matched to its vector type. [`core::simd` mask types by element width](mask-types/INDEX.md).
- Open when lanes of numbers are converted, classified, saturated, counted or reduced to a scalar. [Numeric SIMD traits: `SimdFloat`, `SimdInt` and `SimdUint`](num/INDEX.md).
- Open when vectors are compared lane by lane, or lanes are limited to a range. [SIMD comparison traits: `SimdPartialEq`, `SimdPartialOrd` and `SimdOrd`](cmp/INDEX.md).
- Open when a vector holds one raw pointer per lane and is built, offset or cast. [`std::simd::ptr` module: vectors of raw pointers](ptr/INDEX.md).
- Open when two vectors or masks are merged lane by lane, the vector form of `if` and `else`. [`core::simd::Select` trait: choosing lanes with a mask](select-trait.md).
- Open when lanes are reinterpreted as `u8` in native, big or little endian order, or read back from them. [`core::simd::ToBytes` trait: vectors as bytes](to-bytes-trait.md).
- Open when generic SIMD code bounds the target type of `Simd::cast`. [`core::simd::SimdCast`: elements that `cast` can convert](simd-cast-trait.md).
- Open when generic code is written over `Mask<T, N>` and must bound `T`. [`core::simd::MaskElement`: integer types a mask can hold](mask-element-trait.md).
- Open when a generic or computed index pattern picks elements from one or two vectors. [`core::simd::Swizzle` trait: compile-time element rearrangement](swizzle-trait.md).
- Open when generic code is written over `Simd<T, N>` and must bound `T` or name its mask type. [`core::simd::SimdElement`: types a vector can hold](simd-element-trait.md).
- Open when elements of one or two vectors are rearranged with an index list written in place. [`core::simd::simd_swizzle` macro](simd-swizzle-macro.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
