# `std::num::NonZeroI64`: the alias of `NonZero<i64>`

```rust
pub type NonZeroI64 = NonZero<i64>;
```

`std::num::NonZeroI64`, also `core::num::NonZeroI64`. Stable since 1.34.0.

An [`i64`](../primitive-types/integer-types/signed-types.md) that is known not to equal zero.

This enables some memory layout optimization.
For example, `Option<NonZeroI64>` is the same size as `i64`:

```rust
assert_eq!(size_of::<Option<core::num::NonZeroI64>>(), size_of::<i64>());
```

## Layout

`NonZeroI64` is guaranteed to have the same layout and bit validity as `i64`
with the exception that `0` is not a valid instance.
`Option<NonZeroI64>` is guaranteed to be ABI-compatible with `i64`,
including in FFI.

Thanks to the [null pointer optimization](../option/representation.md#representation),
`NonZeroI64` and `Option<NonZeroI64>`
are guaranteed to have the same size and alignment:

```rust
use std::num::NonZeroI64;

assert_eq!(size_of::<NonZeroI64>(), size_of::<Option<NonZeroI64>>());
assert_eq!(align_of::<NonZeroI64>(), align_of::<Option<NonZeroI64>>());
```

## Compile-time creation

Since both [`Option::unwrap()`](../option/option-enum/unwrap.md) and [`Option::expect()`](../option/option-enum/expect.md) are `const`, it is possible to
define a new
`NonZeroI64`
at compile time via:

```rust
use std::num::NonZeroI64;

const TEN: NonZeroI64 = NonZeroI64::new(10).expect("ten is non-zero");
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2594).
