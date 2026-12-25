# `AtomicBool`: volatile read with `load_volatile`

```rust
pub const unsafe fn load_volatile(self: *const Self, order: Ordering) -> bool
```

`impl Atomic<bool>`. Nightly-only: `atomic_volatile`; const is nightly-only: `atomic_volatile`.

Perform a volatile atomic load from the bool.

`load_volatile` takes an [`Ordering`](../../ordering-enum.md) argument which describes the memory ordering
of this operation. Possible values are [`SeqCst`](../../ordering-enum.md), [`Acquire`](../../ordering-enum.md) and [`Relaxed`](../../ordering-enum.md).

[Volatile reads as externally observable events, with two cases of use](../../../../ptr/read-volatile-function.md).

- [Volatile load inside an allocation: like `load`, never elided or reordered](../load-volatile.md).

- [Volatile load outside every Rust allocation, such as from a device register](../load-volatile.md).

[The volatile access is atomic with the given `order` in both cases](../load-volatile.md).

[Volatile load during const evaluation](../load-volatile.md).

## Safety

Behavior is undefined if any of the following conditions are violated:

* [`self` must be valid for reads or lie outside every Rust allocation](../load-volatile.md#safety).

* Reading from `self` must produce a properly initialized value of type `bool`.

## Panics

Panics if `order` is [`Release`](../../ordering-enum.md) or [`AcqRel`](../../ordering-enum.md).

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L804).
