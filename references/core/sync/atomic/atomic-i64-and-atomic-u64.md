# `AtomicI64` and `AtomicU64`: the 64-bit atomic integers

## `AtomicI64` type alias

```rust
pub type AtomicI64 = Atomic<i64>;
```

`std::sync::atomic::AtomicI64`, also `core::sync::atomic::AtomicI64`. Stable since 1.34.0.

An integer type which can be safely shared between threads.

This type has the same
size and bit validity
as the underlying integer type, [` i64 `](../../primitive-types/integer-types/signed-types.md).
However, the alignment of this type is always equal to its size, even on targets where [`i64`](../../primitive-types/integer-types/signed-types.md) has a lesser alignment.

[Atomic and other types compared, and portability](atomic-i8-and-atomic-u8.md#atomici8-type-alias).

**Note:** This type is only available on platforms that support
atomic loads and stores of [` i64 `](../../primitive-types/integer-types/signed-types.md).

## `AtomicU64` type alias

```rust
pub type AtomicU64 = Atomic<u64>;
```

`std::sync::atomic::AtomicU64`, also `core::sync::atomic::AtomicU64`. Stable since 1.34.0.

An integer type which can be safely shared between threads.

This type has the same
size and bit validity
as the underlying integer type, [` u64 `](../../primitive-types/integer-types/unsigned-types.md).
However, the alignment of this type is always equal to its size, even on targets where [`u64`](../../primitive-types/integer-types/unsigned-types.md) has a lesser alignment.

[Atomic and other types compared, and portability](atomic-i8-and-atomic-u8.md#atomici8-type-alias).

**Note:** This type is only available on platforms that support
atomic loads and stores of [` u64 `](../../primitive-types/integer-types/unsigned-types.md).

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L4135).
