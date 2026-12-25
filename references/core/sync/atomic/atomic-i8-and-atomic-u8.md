# `AtomicI8` and `AtomicU8`: the 8-bit atomic integers

## `AtomicI8` type alias

```rust
pub type AtomicI8 = Atomic<i8>;
```

`std::sync::atomic::AtomicI8`, also `core::sync::atomic::AtomicI8`. Stable since 1.34.0.

An integer type which can be safely shared between threads.

This type has the same
size, alignment, and bit validity
as the underlying integer type, [` i8 `](../../primitive-types/integer-types/signed-types.md).

For more about the differences between atomic types and
non-atomic types as well as information about the portability of
this type, please see the [module-level documentation](atomic-module.md).

**Note:** This type is only available on platforms that support
atomic loads and stores of [` i8 `](../../primitive-types/integer-types/signed-types.md).

## `AtomicU8` type alias

```rust
pub type AtomicU8 = Atomic<u8>;
```

`std::sync::atomic::AtomicU8`, also `core::sync::atomic::AtomicU8`. Stable since 1.34.0.

An integer type which can be safely shared between threads.

This type has the same
size, alignment, and bit validity
as the underlying integer type, [` u8 `](../../primitive-types/integer-types/unsigned-types.md).

For more about the differences between atomic types and
non-atomic types as well as information about the portability of
this type, please see the [module-level documentation](atomic-module.md).

**Note:** This type is only available on platforms that support
atomic loads and stores of [` u8 `](../../primitive-types/integer-types/unsigned-types.md).

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L4021).
