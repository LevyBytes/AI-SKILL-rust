# Atomic integers: volatile write with `store_volatile`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

```rust
pub const unsafe fn store_volatile(self: *const Self, val: i64, order: Ordering)
```

`impl Atomic<i64>`. Nightly-only: `atomic_volatile`; const is nightly-only: `atomic_volatile`.

Performs a volatile store into the atomic integer.

`store_volatile` takes an [`Ordering`](../../ordering-enum.md) argument which describes the memory ordering
of this operation. Possible values are [`SeqCst`](../../ordering-enum.md), [`Release`](../../ordering-enum.md) and [`Relaxed`](../../ordering-enum.md).

[Volatile writes as externally observable events, with two cases of use](../../../../ptr/write-volatile-function.md).

- [Volatile store inside an allocation: like `store`, never elided or reordered](../store-volatile.md).

- [Volatile store outside every Rust allocation, such as to a device register](../store-volatile.md).

[The volatile access is atomic with the given `order` in both cases](../load-volatile.md).

[Volatile store during const evaluation](../store-volatile.md).

## Safety

Behavior is undefined if any of the following conditions are violated:

* [`self` must be valid for writes or lie outside every Rust allocation](../store-volatile.md#safety).

For `i8` and `u8`:

* `self` must be aligned to
  `align_of::<AtomicI8>()`
  (note that this is always true, since `align_of::<AtomicI8>() == 1`).

For `i16`, `i32`, `i64`, `i128`, `isize`, `u16`, `u32`, `u64`, `u128` and `usize`:

* `self` must be aligned to
  `align_of::<AtomicI64>()`
  (note that on some platforms this can be bigger than `align_of::<i64>()`).

## Panics

Panics if `order` is [`Acquire`](../../ordering-enum.md) or [`AcqRel`](../../ordering-enum.md).

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L4021).
