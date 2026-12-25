# Atomic integers: `from_mut_slice`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `from_mut_slice`

For `i8` and `u8`:

```rust
pub fn from_mut_slice(v: &mut [i8]) -> &mut [Self]
```

`impl Atomic<i8>`. Stable since 1.98.0; const is nightly-only: `const_atomic`.

Get atomic access to a `&mut [i8]` slice.

For `i16`, `i32`, `i64`, `i128`, `isize`, `u16`, `u32`, `u64`, `u128` and `usize`:

```rust
pub fn from_mut_slice(v: &mut [i64]) -> &mut [Self]
```

`impl Atomic<i64>`. Stable since 1.98.0; const is nightly-only: `const_atomic`.

Get atomic access to a `&mut [i64]` slice.

**Note:** This function is only available on targets where `AtomicI64` has the same alignment as `i64`.

### Examples

For `i8`, `i16`, `i32`, `i64`, `isize`, `u8`, `u16`, `u32`, `u64` and `usize`:

```rust,ignore-wasm
use std::sync::atomic::{AtomicI64, Ordering};

let mut some_ints = [0; 10];
let a = &*AtomicI64::from_mut_slice(&mut some_ints);
std::thread::scope(|s| {
    for i in 0..a.len() {
        s.spawn(move || a[i].store(i as _, Ordering::Relaxed));
    }
});
for (i, n) in some_ints.into_iter().enumerate() {
    assert_eq!(i, n as usize);
}
```

For `i128` and `u128`:

```rust,ignore-wasm
#![feature(integer_atomics)]

use std::sync::atomic::{AtomicI128, Ordering};

let mut some_ints = [0; 10];
let a = &*AtomicI128::from_mut_slice(&mut some_ints);
std::thread::scope(|s| {
    for i in 0..a.len() {
        s.spawn(move || a[i].store(i as _, Ordering::Relaxed));
    }
});
for (i, n) in some_ints.into_iter().enumerate() {
    assert_eq!(i, n as usize);
}
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L4021).
