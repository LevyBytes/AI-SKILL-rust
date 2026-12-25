# Atomic integers: creating and unwrapping with `new` and `into_inner`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `new`

```rust
#[must_use]
pub const fn new(v: i64) -> Self
```

For `i8`, `i16`, `i32`, `i64`, `u8`, `u16`, `u32` and `u64`:

`impl Atomic<i64>`. Stable since 1.34.0; const since 1.34.0.

For `i128` and `u128`:

`impl Atomic<i128>`. Nightly-only: `integer_atomics`; const is nightly-only: `integer_atomics`.

For `isize` and `usize`:

`impl Atomic<isize>`. Stable since 1.0.0; const since 1.24.0.

For all these types:

Creates a new atomic integer.

### Examples

For `i8`, `i16`, `i32`, `i64`, `isize`, `u8`, `u16`, `u32`, `u64` and `usize`:

```rust
use std::sync::atomic::AtomicI64;

let atomic_forty_two = AtomicI64::new(42);
```

For `i128` and `u128`:

```rust
#![feature(integer_atomics)]

use std::sync::atomic::AtomicI128;

let atomic_forty_two = AtomicI128::new(42);
```

## `into_inner`

```rust
pub const fn into_inner(self) -> i64
```

For `i8`, `i16`, `i32`, `i64`, `u8`, `u16`, `u32` and `u64`:

`impl Atomic<i64>`. Stable since 1.34.0; const since 1.79.0.

For `i128` and `u128`:

`impl Atomic<i128>`. Nightly-only: `integer_atomics`; const is nightly-only: `integer_atomics`.

For `isize` and `usize`:

`impl Atomic<isize>`. Stable since 1.15.0; const since 1.79.0.

For all these types:

Consumes the atomic and returns the contained value.

This is safe because passing `self` by value guarantees that no other threads are
concurrently accessing the atomic data.

### Examples

For `i8`, `i16`, `i32`, `i64`, `isize`, `u8`, `u16`, `u32`, `u64` and `usize`:

```rust
use std::sync::atomic::AtomicI64;

let some_var = AtomicI64::new(5);
assert_eq!(some_var.into_inner(), 5);
```

For `i128` and `u128`:

```rust
#![feature(integer_atomics)]

use std::sync::atomic::AtomicI128;

let some_var = AtomicI128::new(5);
assert_eq!(some_var.into_inner(), 5);
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L4021).
