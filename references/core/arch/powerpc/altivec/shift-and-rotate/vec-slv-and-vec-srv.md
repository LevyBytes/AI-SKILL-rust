# AltiVec shift by a different count for each byte: `vec_slv` and `vec_srv`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_slv`

```rust
/// Vector Shift Left Variable
///
/// ## Result value
/// Let v be a 17-byte vector formed from a in bytes `[0:15]` and a zero byte in element 16.
/// Then each byte element i of r is determined as follows. The start bit sb is
/// obtained from bits 5:7 of byte element i of b. Then the contents of bits sb:sb+7 of the
/// halfword in byte elements i:i+1 of v are placed into byte element i of r.
///
/// ## Endian considerations
/// All bit and byte element numbers are specified in big-endian order. This intrinsic is not
/// endian-neutral.
#[target_feature(enable = "power9-altivec")]
pub unsafe fn vec_slv(
    a: vector_unsigned_char,
    b: vector_unsigned_char,
) -> vector_unsigned_char;
```

## `vec_srv`

```rust
/// Vector Shift Right Variable
///
/// ## Result value
/// Let v be a 17-byte vector formed from a zero byte in element 0 and the elements of
/// a in bytes `[1:16]`. Then each byte element i of r is determined as follows. The start bit sb is
/// obtained from bits 5:7 of byte element i of b. Then the contents of bits (8 – sb):(15 – sb) of
/// the halfword in byte elements i:i+1 of v are placed into byte element i of r.
///
/// ## Endian considerations
/// All bit and byte element numbers are specified in big-endian order. This intrinsic is not
/// endian-neutral.
#[target_feature(enable = "power9-altivec")]
pub unsafe fn vec_srv(
    a: vector_unsigned_char,
    b: vector_unsigned_char,
) -> vector_unsigned_char;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L3576).
