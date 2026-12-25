# `AtomicI16` and `AtomicU16`: the 16-bit atomic integers

## `AtomicI16` type alias

```rust
pub type AtomicI16 = Atomic<i16>;
```

`std::sync::atomic::AtomicI16`, also `core::sync::atomic::AtomicI16`. Stable since 1.34.0.

An integer type which can be safely shared between threads.

This type has the same
size and bit validity
as the underlying integer type, [` i16 `](../../primitive-types/integer-types/signed-types.md).
However, the alignment of this type is always equal to its size, even on targets where [`i16`](../../primitive-types/integer-types/signed-types.md) has a lesser alignment.

[Atomic and other types compared, and portability](atomic-i8-and-atomic-u8.md#atomici8-type-alias).

**Note:** This type is only available on platforms that support
atomic loads and stores of [` i16 `](../../primitive-types/integer-types/signed-types.md).

## `AtomicU16` type alias

```rust
pub type AtomicU16 = Atomic<u16>;
```

`std::sync::atomic::AtomicU16`, also `core::sync::atomic::AtomicU16`. Stable since 1.34.0.

An integer type which can be safely shared between threads.

This type has the same
size and bit validity
as the underlying integer type, [` u16 `](../../primitive-types/integer-types/unsigned-types.md).
However, the alignment of this type is always equal to its size, even on targets where [`u16`](../../primitive-types/integer-types/unsigned-types.md) has a lesser alignment.

[Atomic and other types compared, and portability](atomic-i8-and-atomic-u8.md#atomici8-type-alias).

**Note:** This type is only available on platforms that support
atomic loads and stores of [` u16 `](../../primitive-types/integer-types/unsigned-types.md).

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L4059).
