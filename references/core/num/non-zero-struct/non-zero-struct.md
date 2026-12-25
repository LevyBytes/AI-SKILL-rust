# `std::num::NonZero<T>`: layout, `Option<NonZero<T>>` and allowed types

`std::num::NonZero`, also `core::num::NonZero`.

```rust
#[repr(transparent)]
pub struct NonZero<T: ZeroablePrimitive>(/* private fields */);
```

Stable since 1.79.0.

A value that is known not to equal zero.

This enables some memory layout optimization.
For example, `Option<NonZero<u32>>` is the same size as `u32`:

```rust
use core::num::NonZero;

assert_eq!(size_of::<Option<NonZero<u32>>>(), size_of::<u32>());
```

## Layout

`NonZero<T>` is guaranteed to have the same layout and bit validity as `T`
with the exception that the all-zero bit pattern is invalid.
`Option<NonZero<T>>` is guaranteed to be ABI-compatible with `T`, including in
FFI.

Thanks to the [null pointer optimization](../../option/representation.md#representation), `NonZero<T>` and
`Option<NonZero<T>>` are guaranteed to have the same size and alignment:

```rust
use std::num::NonZero;

assert_eq!(size_of::<NonZero<u32>>(), size_of::<Option<NonZero<u32>>>());
assert_eq!(align_of::<NonZero<u32>>(), align_of::<Option<NonZero<u32>>>());
```

## Note on generic usage

`NonZero<T>` can only be used with some standard library primitive types
(such as `u8`, `i32`, and etc.). The type parameter `T` must implement the
internal trait [`ZeroablePrimitive`](../zeroable-primitive-trait.md), which is currently permanently unstable
and cannot be implemented by users. Therefore, you cannot use `NonZero<T>`
with your own types, nor can you implement traits for all `NonZero<T>`,
only for concrete types.

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L112).
