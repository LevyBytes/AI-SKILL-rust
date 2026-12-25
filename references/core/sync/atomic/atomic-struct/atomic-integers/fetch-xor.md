# Atomic integers: `fetch_xor`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `fetch_xor`

For `i8`, `i16`, `i32`, `i64`, `isize`, `u8`, `u16`, `u32`, `u64` and `usize`:

```rust
pub fn fetch_xor(&self, val: i64, order: Ordering) -> i64
```

For `i128` and `u128`:

```rust
pub const fn fetch_xor(&self, val: i128, order: Ordering) -> i128
```

For `i8`, `i16`, `i32`, `i64`, `u8`, `u16`, `u32` and `u64`:

`impl Atomic<i64>`. Stable since 1.34.0; const is nightly-only: `const_atomic`.

For `i128` and `u128`:

`impl Atomic<i128>`. Nightly-only: `integer_atomics`; const is nightly-only: `const_atomic`.

For `isize` and `usize`:

`impl Atomic<isize>`. Stable since 1.0.0; const is nightly-only: `const_atomic`.

For all these types:

Bitwise "xor" with the current value.

Performs a bitwise "xor" operation on the current value and the argument `val`, and
sets the new value to the result.

Returns the previous value.

[The `Ordering` argument of `fetch_xor`](../fetch-xor.md).

For `i8`, `i16`, `i32`, `i64`, `isize`, `u8`, `u16`, `u32`, `u64`, `u128` and `usize`:

**Note**: This method is only available on platforms that support atomic operations on
[`i64`](../../../../primitive-types/integer-types/signed-types.md).

For `i128`:

**Note**: This method is only available on platforms that support atomic operations on
[`i128`](../../../../primitive-types/integer-types/c-abi-compatibility.md).

### Examples

For `i8`, `i16`, `i32`, `i64`, `isize`, `u8`, `u16`, `u32`, `u64` and `usize`:

```rust
use std::sync::atomic::{AtomicI64, Ordering};

let foo = AtomicI64::new(0b101101);
assert_eq!(foo.fetch_xor(0b110011, Ordering::SeqCst), 0b101101);
assert_eq!(foo.load(Ordering::SeqCst), 0b011110);
```

For `i128` and `u128`:

```rust
#![feature(integer_atomics)]

use std::sync::atomic::{AtomicI128, Ordering};

let foo = AtomicI128::new(0b101101);
assert_eq!(foo.fetch_xor(0b110011, Ordering::SeqCst), 0b101101);
assert_eq!(foo.load(Ordering::SeqCst), 0b011110);
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L4021).
