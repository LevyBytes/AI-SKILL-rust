# `std::num::NonZeroI128`: the alias of `NonZero<i128>`

```rust
pub type NonZeroI128 = NonZero<i128>;
```

`std::num::NonZeroI128`, also `core::num::NonZeroI128`. Stable since 1.34.0.

An [`i128`](../primitive-types/integer-types/c-abi-compatibility.md) that is known not to equal zero.

This enables some memory layout optimization.
For example, `Option<NonZeroI128>` is the same size as `i128`:

```rust
assert_eq!(size_of::<Option<core::num::NonZeroI128>>(), size_of::<i128>());
```

## Layout

`NonZeroI128` is guaranteed to have the same layout and bit validity as `i128`
with the exception that `0` is not a valid instance.
`Option<NonZeroI128>` is guaranteed to be ABI-compatible with `i128`,
including in FFI.

Thanks to the [null pointer optimization](../option/representation.md#representation),
`NonZeroI128` and `Option<NonZeroI128>`
are guaranteed to have the same size and alignment:

```rust
use std::num::NonZeroI128;

assert_eq!(size_of::<NonZeroI128>(), size_of::<Option<NonZeroI128>>());
assert_eq!(align_of::<NonZeroI128>(), align_of::<Option<NonZeroI128>>());
```

## Compile-time creation

Since both [`Option::unwrap()`](../option/option-enum/unwrap.md) and [`Option::expect()`](../option/option-enum/expect.md) are `const`, it is possible to
define a new
`NonZeroI128`
at compile time via:

```rust
use std::num::NonZeroI128;

const TEN: NonZeroI128 = NonZeroI128::new(10).expect("ten is non-zero");
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2606).
