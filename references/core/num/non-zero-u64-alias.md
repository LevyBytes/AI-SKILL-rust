# `std::num::NonZeroU64`: the alias of `NonZero<u64>`

```rust
pub type NonZeroU64 = NonZero<u64>;
```

`std::num::NonZeroU64`, also `core::num::NonZeroU64`. Stable since 1.28.0.

A [`u64`](../primitive-types/integer-types/unsigned-types.md) that is known not to equal zero.

This enables some memory layout optimization.
For example, `Option<NonZeroU64>` is the same size as `u64`:

```rust
assert_eq!(size_of::<Option<core::num::NonZeroU64>>(), size_of::<u64>());
```

## Layout

`NonZeroU64` is guaranteed to have the same layout and bit validity as `u64`
with the exception that `0` is not a valid instance.
`Option<NonZeroU64>` is guaranteed to be ABI-compatible with `u64`,
including in FFI.

Thanks to the [null pointer optimization](../option/representation.md#representation),
`NonZeroU64` and `Option<NonZeroU64>`
are guaranteed to have the same size and alignment:

```rust
use std::num::NonZeroU64;

assert_eq!(size_of::<NonZeroU64>(), size_of::<Option<NonZeroU64>>());
assert_eq!(align_of::<NonZeroU64>(), align_of::<Option<NonZeroU64>>());
```

## Compile-time creation

Since both [`Option::unwrap()`](../option/option-enum/unwrap.md) and [`Option::expect()`](../option/option-enum/expect.md) are `const`, it is possible to
define a new
`NonZeroU64`
at compile time via:

```rust
use std::num::NonZeroU64;

const TEN: NonZeroU64 = NonZeroU64::new(10).expect("ten is non-zero");
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2495).
