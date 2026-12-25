# `std::num::NonZeroIsize`: the alias of `NonZero<isize>`

```rust
pub type NonZeroIsize = NonZero<isize>;
```

`std::num::NonZeroIsize`, also `core::num::NonZeroIsize`. Stable since 1.34.0.

An [`isize`](../primitive-types/integer-types/signed-types.md) that is known not to equal zero.

This enables some memory layout optimization.
For example, `Option<NonZeroIsize>` is the same size as `isize`:

```rust
assert_eq!(size_of::<Option<core::num::NonZeroIsize>>(), size_of::<isize>());
```

## Layout

`NonZeroIsize` is guaranteed to have the same layout and bit validity as `isize`
with the exception that `0` is not a valid instance.
`Option<NonZeroIsize>` is guaranteed to be ABI-compatible with `isize`,
including in FFI.

Thanks to the [null pointer optimization](../option/representation.md#representation),
`NonZeroIsize` and `Option<NonZeroIsize>`
are guaranteed to have the same size and alignment:

```rust
use std::num::NonZeroIsize;

assert_eq!(size_of::<NonZeroIsize>(), size_of::<Option<NonZeroIsize>>());
assert_eq!(align_of::<NonZeroIsize>(), align_of::<Option<NonZeroIsize>>());
```

## Compile-time creation

Since both [`Option::unwrap()`](../option/option-enum/unwrap.md) and [`Option::expect()`](../option/option-enum/expect.md) are `const`, it is possible to
define a new
`NonZeroIsize`
at compile time via:

```rust
use std::num::NonZeroIsize;

const TEN: NonZeroIsize = NonZeroIsize::new(10).expect("ten is non-zero");
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2645).
