# Atomic integers: conditional store in a loop with `compare_exchange_weak`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

For `i8`, `i16`, `i32`, `i64`, `isize`, `u8`, `u16`, `u32`, `u64` and `usize`:

```rust
pub fn compare_exchange_weak(
    &self,
    current: i64,
    new: i64,
    success: Ordering,
    failure: Ordering,
) -> Result<i64, i64>
```

For `i128` and `u128`:

```rust
pub const fn compare_exchange_weak(
    &self,
    current: i128,
    new: i128,
    success: Ordering,
    failure: Ordering,
) -> Result<i128, i128>
```

For `i8`, `i16`, `i32`, `i64`, `u8`, `u16`, `u32` and `u64`:

`impl Atomic<i64>`. Stable since 1.34.0; const is nightly-only: `const_atomic`.

For `i128` and `u128`:

`impl Atomic<i128>`. Nightly-only: `integer_atomics`; const is nightly-only: `const_atomic`.

For `isize` and `usize`:

`impl Atomic<isize>`. Stable since 1.10.0; const is nightly-only: `const_atomic`.

For all these types:

Stores a value into the atomic integer if the current value is the same as
the `current` value.

Unlike [`AtomicI64::compare_exchange`](compare-exchange.md),
this function is allowed to spuriously fail even
when the comparison succeeds, which can result in more efficient code on some
platforms. The return value is a result indicating whether the new value was
written and containing the previous value.

[The two `Ordering` arguments of `compare_exchange_weak`](../compare-exchange-weak.md).

For `i8`, `i16`, `i32`, `i64`, `isize`, `u8`, `u16`, `u32`, `u64`, `u128` and `usize`:

**Note**: This method is only available on platforms that support atomic operations on
[`i64`](../../../../primitive-types/integer-types/signed-types.md).

For `i128`:

**Note**: This method is only available on platforms that support atomic operations on
[`i128`](../../../../primitive-types/integer-types/c-abi-compatibility.md).

## Examples

For `i8`, `i16`, `i32`, `i64`, `isize`, `u8`, `u16`, `u32`, `u64` and `usize`:

```rust
use std::sync::atomic::{AtomicI64, Ordering};

let val = AtomicI64::new(4);

let mut old = val.load(Ordering::Relaxed);
loop {
    let new = old * 2;
    match val.compare_exchange_weak(old, new, Ordering::SeqCst, Ordering::Relaxed) {
        Ok(_) => break,
        Err(x) => old = x,
    }
}
```

## Considerations

[Downsides of compare-and-swap operations: the ABA problem](../compare-exchange.md#considerations).

Examples for [`i128` and `u128`](compare-exchange-weak-examples.md).

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L4021).
