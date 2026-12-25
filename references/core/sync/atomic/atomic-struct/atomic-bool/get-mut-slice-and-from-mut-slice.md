# `AtomicBool`: switching a slice between atomic and plain access with `get_mut_slice` and `from_mut_slice`

## `get_mut_slice`

```rust
pub fn get_mut_slice(this: &mut [Self]) -> &mut [bool]
```

`impl Atomic<bool>`. Stable since 1.98.0; const is nightly-only: `const_atomic`.

Gets non-atomic access to a `&mut [AtomicBool]` slice.

This is safe because the mutable reference guarantees that no other threads are
concurrently accessing the atomic data.

### Examples

```rust,ignore-wasm
use std::sync::atomic::{AtomicBool, Ordering};

let mut some_bools = [const { AtomicBool::new(false) }; 10];

let view: &mut [bool] = AtomicBool::get_mut_slice(&mut some_bools);
assert_eq!(view, [false; 10]);
view[..5].copy_from_slice(&[true; 5]);

std::thread::scope(|s| {
    for t in &some_bools[..5] {
        s.spawn(move || assert_eq!(t.load(Ordering::Relaxed), true));
    }

    for f in &some_bools[5..] {
        s.spawn(move || assert_eq!(f.load(Ordering::Relaxed), false));
    }
});
```

## `from_mut_slice`

```rust
pub fn from_mut_slice(v: &mut [bool]) -> &mut [Self]
```

`impl Atomic<bool>`. Stable since 1.98.0; const is nightly-only: `const_atomic`.

Gets atomic access to a `&mut [bool]` slice.

### Examples

```rust,ignore-wasm
use std::sync::atomic::{AtomicBool, Ordering};

let mut some_bools = [false; 10];
let a = &*AtomicBool::from_mut_slice(&mut some_bools);
std::thread::scope(|s| {
    for i in 0..a.len() {
        s.spawn(move || a[i].store(true, Ordering::Relaxed));
    }
});
assert_eq!(some_bools, [true; 10]);
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L692).
