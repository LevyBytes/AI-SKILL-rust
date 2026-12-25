# `AtomicIsize` and `AtomicUsize`: the pointer-sized atomic integers

## `AtomicIsize` type alias

```rust
pub type AtomicIsize = Atomic<isize>;
```

`std::sync::atomic::AtomicIsize`, also `core::sync::atomic::AtomicIsize`. Stable since 1.0.0.

An integer type which can be safely shared between threads.

This type has the same
size and bit validity
as the underlying integer type, [` isize `](../../primitive-types/integer-types/signed-types.md).
However, the alignment of this type is always equal to its size, even on targets where [`isize`](../../primitive-types/integer-types/signed-types.md) has a lesser alignment.

[Atomic and other types compared, and portability](atomic-i8-and-atomic-u8.md#atomici8-type-alias).

**Note:** This type is only available on platforms that support
atomic loads and stores of [` isize `](../../primitive-types/integer-types/signed-types.md).

## `AtomicUsize` type alias

```rust
pub type AtomicUsize = Atomic<usize>;
```

`std::sync::atomic::AtomicUsize`, also `core::sync::atomic::AtomicUsize`. Stable since 1.0.0.

An integer type which can be safely shared between threads.

This type has the same
size and bit validity
as the underlying integer type, [` usize `](../../primitive-types/integer-types/unsigned-types.md).
However, the alignment of this type is always equal to its size, even on targets where [`usize`](../../primitive-types/integer-types/unsigned-types.md) has a lesser alignment.

[Atomic and other types compared, and portability](atomic-i8-and-atomic-u8.md#atomici8-type-alias).

**Note:** This type is only available on platforms that support
atomic loads and stores of [` usize `](../../primitive-types/integer-types/unsigned-types.md).

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L4278).
