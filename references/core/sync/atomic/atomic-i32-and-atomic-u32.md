# `AtomicI32` and `AtomicU32`: the 32-bit atomic integers

## `AtomicI32` type alias

```rust
pub type AtomicI32 = Atomic<i32>;
```

`std::sync::atomic::AtomicI32`, also `core::sync::atomic::AtomicI32`. Stable since 1.34.0.

An integer type which can be safely shared between threads.

This type has the same
size and bit validity
as the underlying integer type, [` i32 `](../../primitive-types/integer-types/signed-types.md).
However, the alignment of this type is always equal to its size, even on targets where [`i32`](../../primitive-types/integer-types/signed-types.md) has a lesser alignment.

[Atomic and other types compared, and portability](atomic-i8-and-atomic-u8.md#atomici8-type-alias).

**Note:** This type is only available on platforms that support
atomic loads and stores of [` i32 `](../../primitive-types/integer-types/signed-types.md).

## `AtomicU32` type alias

```rust
pub type AtomicU32 = Atomic<u32>;
```

`std::sync::atomic::AtomicU32`, also `core::sync::atomic::AtomicU32`. Stable since 1.34.0.

An integer type which can be safely shared between threads.

This type has the same
size and bit validity
as the underlying integer type, [` u32 `](../../primitive-types/integer-types/unsigned-types.md).
However, the alignment of this type is always equal to its size, even on targets where [`u32`](../../primitive-types/integer-types/unsigned-types.md) has a lesser alignment.

[Atomic and other types compared, and portability](atomic-i8-and-atomic-u8.md#atomici8-type-alias).

**Note:** This type is only available on platforms that support
atomic loads and stores of [` u32 `](../../primitive-types/integer-types/unsigned-types.md).

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L4097).
