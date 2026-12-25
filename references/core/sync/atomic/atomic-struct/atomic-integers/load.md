# Atomic integers: `load`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `load`

For `i8`, `i16`, `i32`, `i64`, `isize`, `u8`, `u16`, `u32`, `u64` and `usize`:

```rust
pub fn load(&self, order: Ordering) -> i64
```

For `i128` and `u128`:

```rust
pub const fn load(&self, order: Ordering) -> i128
```

For `i8`, `i16`, `i32`, `i64`, `u8`, `u16`, `u32` and `u64`:

`impl Atomic<i64>`. Stable since 1.34.0; const is nightly-only: `const_atomic`.

For `i128` and `u128`:

`impl Atomic<i128>`. Nightly-only: `integer_atomics`; const is nightly-only: `const_atomic`.

For `isize` and `usize`:

`impl Atomic<isize>`. Stable since 1.0.0; const is nightly-only: `const_atomic`.

For all these types:

Loads a value from the atomic integer.

`load` takes an [`Ordering`](../../ordering-enum.md) argument which describes the memory ordering of this operation.
Possible values are [`SeqCst`](../../ordering-enum.md), [`Acquire`](../../ordering-enum.md) and [`Relaxed`](../../ordering-enum.md).

### Panics

Panics if `order` is [`Release`](../../ordering-enum.md) or [`AcqRel`](../../ordering-enum.md).

### Examples

For `i8`, `i16`, `i32`, `i64`, `isize`, `u8`, `u16`, `u32`, `u64` and `usize`:

```rust
use std::sync::atomic::{AtomicI64, Ordering};

let some_var = AtomicI64::new(5);

assert_eq!(some_var.load(Ordering::Relaxed), 5);
```

For `i128` and `u128`:

```rust
#![feature(integer_atomics)]

use std::sync::atomic::{AtomicI128, Ordering};

let some_var = AtomicI128::new(5);

assert_eq!(some_var.load(Ordering::Relaxed), 5);
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L4021).
