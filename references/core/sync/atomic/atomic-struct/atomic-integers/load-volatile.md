# Atomic integers: volatile read with `load_volatile`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

```rust
pub const unsafe fn load_volatile(self: *const Self, order: Ordering) -> i64
```

`impl Atomic<i64>`. Nightly-only: `atomic_volatile`; const is nightly-only: `atomic_volatile`.

Perform a volatile load from the atomic integer.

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

For `i8` and `u8`:

* `self` must be aligned to
  `align_of::<AtomicI8>()`
  (note that this is always true, since `align_of::<AtomicI8>() == 1`).

For `i16`, `i32`, `i64`, `i128`, `isize`, `u16`, `u32`, `u64`, `u128` and `usize`:

* `self` must be aligned to
  `align_of::<AtomicI64>()`
  (note that on some platforms this can be bigger than `align_of::<i64>()`).

For all these types:

* Reading from `self` must produce a properly initialized value of the underlying
  integer type.

## Panics

Panics if `order` is [`Release`](../../ordering-enum.md) or [`AcqRel`](../../ordering-enum.md).

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L4021).
