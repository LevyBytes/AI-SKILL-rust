# Atomic integers: deprecated `compare_and_swap` and its replacement

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

For `i8`, `i16`, `i32`, `i64`, `isize`, `u8`, `u16`, `u32`, `u64` and `usize`:

```rust
pub fn compare_and_swap(&self, current: i64, new: i64, order: Ordering) -> i64
```

For `i128` and `u128`:

```rust
pub const fn compare_and_swap(&self, current: i128, new: i128, order: Ordering) -> i128
```

For `i8`, `i16`, `i32`, `i64`, `u8`, `u16`, `u32` and `u64`:

`impl Atomic<i64>`. Stable since 1.34.0; const is nightly-only: `const_atomic`. Deprecated since 1.50.0: Use `compare_exchange` or `compare_exchange_weak` instead.

For `i128` and `u128`:

`impl Atomic<i128>`. Nightly-only: `integer_atomics`; const is nightly-only: `const_atomic`. Deprecated since 1.50.0: Use `compare_exchange` or `compare_exchange_weak` instead.

For `isize` and `usize`:

`impl Atomic<isize>`. Stable since 1.0.0; const is nightly-only: `const_atomic`. Deprecated since 1.50.0: Use `compare_exchange` or `compare_exchange_weak` instead.

For all these types:

Stores a value into the atomic integer if the current value is the same as
the `current` value.

The return value is always the previous value. If it is equal to `current`, then the
value was updated.

[The `Ordering` argument of `compare_and_swap`](../compare-and-swap.md).

For `i8`, `i16`, `i32`, `i64`, `isize`, `u8`, `u16`, `u32`, `u64`, `u128` and `usize`:

**Note**: This method is only available on platforms that support atomic operations on
[`i64`](../../../../primitive-types/integer-types/signed-types.md).

For `i128`:

**Note**: This method is only available on platforms that support atomic operations on
[`i128`](../../../../primitive-types/integer-types/c-abi-compatibility.md).

## Migrating to `compare_exchange` and `compare_exchange_weak`

`compare_and_swap` is equivalent to `compare_exchange` with the following mapping for
memory orderings:

Original | Success | Failure
-------- | ------- | -------
Relaxed  | Relaxed | Relaxed
Acquire  | Acquire | Acquire
Release  | Release | Relaxed
AcqRel   | AcqRel  | Acquire
SeqCst   | SeqCst  | SeqCst

[Return types of `compare_and_swap` and `compare_exchange`](../compare-and-swap.md#migrating-to-compare_exchange-and-compare_exchange_weak).

[When to migrate to `compare_exchange_weak`](../compare-and-swap.md#migrating-to-compare_exchange-and-compare_exchange_weak).

## Examples

For `i8`, `i16`, `i32`, `i64`, `isize`, `u8`, `u16`, `u32`, `u64` and `usize`:

```rust
use std::sync::atomic::{AtomicI64, Ordering};

let some_var = AtomicI64::new(5);

assert_eq!(some_var.compare_and_swap(5, 10, Ordering::Relaxed), 5);
assert_eq!(some_var.load(Ordering::Relaxed), 10);

assert_eq!(some_var.compare_and_swap(6, 12, Ordering::Relaxed), 10);
assert_eq!(some_var.load(Ordering::Relaxed), 10);
```

Examples for [`i128` and `u128`](compare-and-swap-examples.md).

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L4021).
