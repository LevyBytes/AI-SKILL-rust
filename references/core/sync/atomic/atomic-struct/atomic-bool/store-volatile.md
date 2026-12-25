# `AtomicBool`: volatile write with `store_volatile`

```rust
pub const unsafe fn store_volatile(self: *const Self, val: bool, order: Ordering)
```

`impl Atomic<bool>`. Nightly-only: `atomic_volatile`; const is nightly-only: `atomic_volatile`.

Performs a volatile atomic store into the bool.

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

## Panics

Panics if `order` is [`Acquire`](../../ordering-enum.md) or [`AcqRel`](../../ordering-enum.md).

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L869).
