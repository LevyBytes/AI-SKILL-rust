# Counting set bits with `ctpop`, reversing bytes and bits with `bswap` and `bitreverse`

## `ctpop`

```rust
pub const fn ctpop<T: Copy>(x: T) -> u32
```

`std::intrinsics::ctpop`, also `core::intrinsics::ctpop`. Nightly-only: `core_intrinsics`.

Returns the number of bits set in an integer type `T`

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

The stabilized versions of this intrinsic are available on the integer
primitives via the `count_ones` method. For example,
[`u32::count_ones`](../../primitive-types/integer-types/bit-operations/count-ones.md#count_ones)

## `bswap`

```rust
pub const fn bswap<T: Copy>(x: T) -> T
```

`std::intrinsics::bswap`, also `core::intrinsics::bswap`. Nightly-only: `core_intrinsics`.

Reverses the bytes in an integer type `T`.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

The stabilized versions of this intrinsic are available on the integer
primitives via the `swap_bytes` method. For example,
[`u32::swap_bytes`](../../primitive-types/integer-types/byte-order/swap-bytes.md)

## `bitreverse`

```rust
pub const fn bitreverse<T: Copy>(x: T) -> T
```

`std::intrinsics::bitreverse`, also `core::intrinsics::bitreverse`. Nightly-only: `core_intrinsics`.

Reverses the bits in an integer type `T`.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

The stabilized versions of this intrinsic are available on the integer
primitives via the `reverse_bits` method. For example,
[`u32::reverse_bits`](../../primitive-types/integer-types/bit-operations/reverse-bits.md)

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L1779).
