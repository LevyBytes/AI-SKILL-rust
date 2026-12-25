# `std::num::NonZeroI8`: the alias of `NonZero<i8>`

```rust
pub type NonZeroI8 = NonZero<i8>;
```

`std::num::NonZeroI8`, also `core::num::NonZeroI8`. Stable since 1.34.0.

An [`i8`](../primitive-types/integer-types/signed-types.md) that is known not to equal zero.

This enables some memory layout optimization.
For example, `Option<NonZeroI8>` is the same size as `i8`:

```rust
assert_eq!(size_of::<Option<core::num::NonZeroI8>>(), size_of::<i8>());
```

## Layout

`NonZeroI8` is guaranteed to have the same layout and bit validity as `i8`
with the exception that `0` is not a valid instance.
`Option<NonZeroI8>` is guaranteed to be ABI-compatible with `i8`,
including in FFI.

Thanks to the [null pointer optimization](../option/representation.md#representation),
`NonZeroI8` and `Option<NonZeroI8>`
are guaranteed to have the same size and alignment:

```rust
use std::num::NonZeroI8;

assert_eq!(size_of::<NonZeroI8>(), size_of::<Option<NonZeroI8>>());
assert_eq!(align_of::<NonZeroI8>(), align_of::<Option<NonZeroI8>>());
```

## Compile-time creation

Since both [`Option::unwrap()`](../option/option-enum/unwrap.md) and [`Option::expect()`](../option/option-enum/expect.md) are `const`, it is possible to
define a new
`NonZeroI8`
at compile time via:

```rust
use std::num::NonZeroI8;

const TEN: NonZeroI8 = NonZeroI8::new(10).expect("ten is non-zero");
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
