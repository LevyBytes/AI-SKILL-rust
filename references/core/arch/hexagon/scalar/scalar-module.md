# `core::arch::hexagon::scalar`: `Q6_` naming and architecture versions

Module `core::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

Scalar intrinsics for Hexagon DSP operations
Hexagon scalar intrinsics

This module provides intrinsics for scalar (non-HVX) Hexagon DSP operations,
including arithmetic, multiply, shift, saturate, compare, and floating-point
operations.

[Hexagon V68 Programmer's Reference Manual](https://docs.qualcomm.com/doc/80-N2040-45)

## Naming Convention

Function names preserve the original Q6 naming case because the convention
uses case to distinguish register types:

- `P` (uppercase) = 64-bit register pair (`Word64`)
- `p` (lowercase) = predicate register (`Byte`)

For example, `Q6_P_and_PP` operates on 64-bit pairs while `Q6_p_and_pp`
operates on predicate registers.

## Architecture Versions

Most scalar intrinsics are available on all Hexagon architectures.
Some intrinsics require specific architecture versions (v60, v62, v65,
v66, v67, v68, or v67+audio) and carry
`#[target_feature(enable = "v68")]` (or the appropriate version).
Enable these with `-C target-feature=+v68` or by setting the target CPU
via `-C target-cpu=hexagonv68`.

Each version includes all features from previous versions.

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L2).
