# `std::num::NonZeroU32`: the alias of `NonZero<u32>`

```rust
pub type NonZeroU32 = NonZero<u32>;
```

`std::num::NonZeroU32`, also `core::num::NonZeroU32`. Stable since 1.28.0.

A [`u32`](../primitive-types/integer-types/unsigned-types.md) that is known not to equal zero.

This enables some memory layout optimization.
For example, `Option<NonZeroU32>` is the same size as `u32`:

```rust
assert_eq!(size_of::<Option<core::num::NonZeroU32>>(), size_of::<u32>());
```

## Layout

`NonZeroU32` is guaranteed to have the same layout and bit validity as `u32`
with the exception that `0` is not a valid instance.
`Option<NonZeroU32>` is guaranteed to be ABI-compatible with `u32`,
including in FFI.

Thanks to the [null pointer optimization](../option/representation.md#representation),
`NonZeroU32` and `Option<NonZeroU32>`
are guaranteed to have the same size and alignment:

```rust
use std::num::NonZeroU32;

assert_eq!(size_of::<NonZeroU32>(), size_of::<Option<NonZeroU32>>());
assert_eq!(align_of::<NonZeroU32>(), align_of::<Option<NonZeroU32>>());
```

## Compile-time creation

Since both [`Option::unwrap()`](../option/option-enum/unwrap.md) and [`Option::expect()`](../option/option-enum/expect.md) are `const`, it is possible to
define a new
`NonZeroU32`
at compile time via:

```rust
use std::num::NonZeroU32;

const TEN: NonZeroU32 = NonZeroU32::new(10).expect("ten is non-zero");
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2483).
