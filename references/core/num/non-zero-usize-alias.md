# `std::num::NonZeroUsize`: the alias of `NonZero<usize>`

```rust
pub type NonZeroUsize = NonZero<usize>;
```

`std::num::NonZeroUsize`, also `core::num::NonZeroUsize`. Stable since 1.28.0.

A [`usize`](../primitive-types/integer-types/unsigned-types.md) that is known not to equal zero.

This enables some memory layout optimization.
For example, `Option<NonZeroUsize>` is the same size as `usize`:

```rust
assert_eq!(size_of::<Option<core::num::NonZeroUsize>>(), size_of::<usize>());
```

## Layout

`NonZeroUsize` is guaranteed to have the same layout and bit validity as `usize`
with the exception that `0` is not a valid instance.
`Option<NonZeroUsize>` is guaranteed to be ABI-compatible with `usize`,
including in FFI.

Thanks to the [null pointer optimization](../option/representation.md#representation),
`NonZeroUsize` and `Option<NonZeroUsize>`
are guaranteed to have the same size and alignment:

```rust
use std::num::NonZeroUsize;

assert_eq!(size_of::<NonZeroUsize>(), size_of::<Option<NonZeroUsize>>());
assert_eq!(align_of::<NonZeroUsize>(), align_of::<Option<NonZeroUsize>>());
```

## Compile-time creation

Since both [`Option::unwrap()`](../option/option-enum/unwrap.md) and [`Option::expect()`](../option/option-enum/expect.md) are `const`, it is possible to
define a new
`NonZeroUsize`
at compile time via:

```rust
use std::num::NonZeroUsize;

const TEN: NonZeroUsize = NonZeroUsize::new(10).expect("ten is non-zero");
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2546).
