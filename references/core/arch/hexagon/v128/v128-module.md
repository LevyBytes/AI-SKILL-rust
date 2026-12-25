# `core::arch::hexagon::v128`: HVX 128-byte mode, naming and versions

Module `core::arch::hexagon::v128`. Nightly-only: `stdarch_hexagon`.

HVX intrinsics for 128-byte vector mode (1024-bit vectors)
Hexagon HVX 128-byte vector mode intrinsics

This module provides intrinsics for the Hexagon Vector Extensions (HVX)
in 128-byte vector mode (1024-bit vectors).

HVX is a wide vector extension designed for high-performance signal processing.
[Hexagon HVX Programmer's Reference Manual](https://docs.qualcomm.com/doc/80-N2040-61)

## Vector Types

In 128-byte mode:

- `HvxVector` is 1024 bits (128 bytes) containing 32 x 32-bit values
- `HvxVectorPair` is 2048 bits (256 bytes)
- `HvxVectorPred` is 1024 bits (128 bytes) for predicate operations

To use this module, compile with `-C target-feature=+hvx-length128b`.

## Naming Convention

Function names preserve the original Q6 naming case because the convention
uses case to distinguish register types:

- `W` (uppercase) = vector pair (`HvxVectorPair`)
- `V` (uppercase) = vector (`HvxVector`)
- `Q` (uppercase) = predicate (`HvxVectorPred`)
- `R` = scalar register (`i32`)

For example, `Q6_W_vcombine_VV` operates on a vector pair while
`Q6_V_hi_W` extracts a vector from a pair.

## Architecture Versions

Different intrinsics require different HVX architecture versions. Use the
appropriate target feature to enable the required version:

- HVX v60: `-C target-feature=+hvxv60` (basic HVX operations)
- HVX v62: `-C target-feature=+hvxv62`
- HVX v65: `-C target-feature=+hvxv65` (includes floating-point support)
- HVX v66: `-C target-feature=+hvxv66`
- HVX v68: `-C target-feature=+hvxv68`
- HVX v69: `-C target-feature=+hvxv69`
- HVX v73: `-C target-feature=+hvxv73`
- HVX v79: `-C target-feature=+hvxv79`

Each version includes all features from previous versions.

Source: [`v128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/v128.rs#L2).
