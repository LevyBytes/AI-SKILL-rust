# `std::num::NonZeroU128`: the alias of `NonZero<u128>`

```rust
pub type NonZeroU128 = NonZero<u128>;
```

`std::num::NonZeroU128`, also `core::num::NonZeroU128`. Stable since 1.28.0.

A [`u128`](../primitive-types/integer-types/unsigned-types.md) that is known not to equal zero.

This enables some memory layout optimization.
For example, `Option<NonZeroU128>` is the same size as `u128`:

```rust
assert_eq!(size_of::<Option<core::num::NonZeroU128>>(), size_of::<u128>());
```

## Layout

`NonZeroU128` is guaranteed to have the same layout and bit validity as `u128`
with the exception that `0` is not a valid instance.
`Option<NonZeroU128>` is guaranteed to be ABI-compatible with `u128`,
including in FFI.

Thanks to the [null pointer optimization](../option/representation.md#representation),
`NonZeroU128` and `Option<NonZeroU128>`
are guaranteed to have the same size and alignment:

```rust
use std::num::NonZeroU128;

assert_eq!(size_of::<NonZeroU128>(), size_of::<Option<NonZeroU128>>());
assert_eq!(align_of::<NonZeroU128>(), align_of::<Option<NonZeroU128>>());
```

## Compile-time creation

Since both [`Option::unwrap()`](../option/option-enum/unwrap.md) and [`Option::expect()`](../option/option-enum/expect.md) are `const`, it is possible to
define a new
`NonZeroU128`
at compile time via:

```rust
use std::num::NonZeroU128;

const TEN: NonZeroU128 = NonZeroU128::new(10).expect("ten is non-zero");
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2507).
