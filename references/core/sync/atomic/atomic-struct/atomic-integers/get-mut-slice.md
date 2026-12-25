# Atomic integers: `get_mut_slice`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `get_mut_slice`

```rust
pub fn get_mut_slice(this: &mut [Self]) -> &mut [i64]
```

`impl Atomic<i64>`. Stable since 1.98.0; const is nightly-only: `const_atomic`.

Get non-atomic access to a `&mut [AtomicI64]` slice

This is safe because the mutable reference guarantees that no other threads are
concurrently accessing the atomic data.

### Examples

For `i8`, `i16`, `i32`, `i64`, `isize`, `u8`, `u16`, `u32`, `u64` and `usize`:

```rust,ignore-wasm
use std::sync::atomic::{AtomicI64, Ordering};

let mut some_ints = [const { AtomicI64::new(0) }; 10];

let view: &mut [i64] = AtomicI64::get_mut_slice(&mut some_ints);
assert_eq!(view, [0; 10]);
view
    .iter_mut()
    .enumerate()
    .for_each(|(idx, int)| *int = idx as _);

std::thread::scope(|s| {
    some_ints
        .iter()
        .enumerate()
        .for_each(|(idx, int)| {
            s.spawn(move || assert_eq!(int.load(Ordering::Relaxed), idx as _));
        })
});
```

For `i128` and `u128`:

```rust,ignore-wasm
#![feature(integer_atomics)]

use std::sync::atomic::{AtomicI128, Ordering};

let mut some_ints = [const { AtomicI128::new(0) }; 10];

let view: &mut [i128] = AtomicI128::get_mut_slice(&mut some_ints);
assert_eq!(view, [0; 10]);
view
    .iter_mut()
    .enumerate()
    .for_each(|(idx, int)| *int = idx as _);

std::thread::scope(|s| {
    some_ints
        .iter()
        .enumerate()
        .for_each(|(idx, int)| {
            s.spawn(move || assert_eq!(int.load(Ordering::Relaxed), idx as _));
        })
});
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L4021).
