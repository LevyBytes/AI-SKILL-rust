# `AtomicI128` and `AtomicU128`: the 128-bit atomic integers

## `AtomicI128` type alias

```rust
pub type AtomicI128 = Atomic<i128>;
```

`std::sync::atomic::AtomicI128`, also `core::sync::atomic::AtomicI128`. Nightly-only: `integer_atomics`.

An integer type which can be safely shared between threads.

This type has the same
size and bit validity
as the underlying integer type, [` i128 `](../../primitive-types/integer-types/c-abi-compatibility.md).
However, the alignment of this type is always equal to its size, even on targets where [`i128`](../../primitive-types/integer-types/c-abi-compatibility.md) has a lesser alignment.

[Atomic and other types compared, and portability](atomic-i8-and-atomic-u8.md#atomici8-type-alias).

**Note:** This type is only available on platforms that support
atomic loads and stores of [` i128 `](../../primitive-types/integer-types/c-abi-compatibility.md).

## `AtomicU128` type alias

```rust
pub type AtomicU128 = Atomic<u128>;
```

`std::sync::atomic::AtomicU128`, also `core::sync::atomic::AtomicU128`. Nightly-only: `integer_atomics`.

An integer type which can be safely shared between threads.

This type has the same
size and bit validity
as the underlying integer type, [` u128 `](../../primitive-types/integer-types/unsigned-types.md).
However, the alignment of this type is always equal to its size, even on targets where [`u128`](../../primitive-types/integer-types/unsigned-types.md) has a lesser alignment.

[Atomic and other types compared, and portability](atomic-i8-and-atomic-u8.md#atomici8-type-alias).

**Note:** This type is only available on platforms that support
atomic loads and stores of [` u128 `](../../primitive-types/integer-types/unsigned-types.md).

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L4173).
