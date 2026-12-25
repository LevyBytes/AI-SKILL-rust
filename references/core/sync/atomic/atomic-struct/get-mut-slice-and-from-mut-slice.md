# `AtomicPtr`: switching a slice between atomic and plain access with `get_mut_slice` and `from_mut_slice`

## `get_mut_slice` for `Atomic<*mut T>`

```rust
pub fn get_mut_slice(this: &mut [Self]) -> &mut [*mut T]
```

`impl<T> Atomic<*mut T>`. Stable since 1.98.0; const is nightly-only: `const_atomic`.

Gets non-atomic access to a `&mut [AtomicPtr]` slice.

This is safe because the mutable reference guarantees that no other threads are
concurrently accessing the atomic data.

### Examples

```rust,ignore-wasm
use std::ptr::null_mut;
use std::sync::atomic::{AtomicPtr, Ordering};

let mut some_ptrs = [const { AtomicPtr::new(null_mut::<String>()) }; 10];

let view: &mut [*mut String] = AtomicPtr::get_mut_slice(&mut some_ptrs);
assert_eq!(view, [null_mut::<String>(); 10]);
view
    .iter_mut()
    .enumerate()
    .for_each(|(i, ptr)| *ptr = Box::into_raw(Box::new(format!("iteration#{i}"))));

std::thread::scope(|s| {
    for ptr in &some_ptrs {
        s.spawn(move || {
            let ptr = ptr.load(Ordering::Relaxed);
            assert!(!ptr.is_null());

            let name = unsafe { Box::from_raw(ptr) };
            println!("Hello, {name}!");
        });
    }
});
```

## `from_mut_slice` for `Atomic<*mut T>`

```rust
pub fn from_mut_slice(v: &mut [*mut T]) -> &mut [Self]
```

`impl<T> Atomic<*mut T>`. Stable since 1.98.0; const is nightly-only: `const_atomic`.

Gets atomic access to a slice of pointers.

**Note:** This function is only available on targets where `AtomicPtr<T>` has the same alignment as `*const T`

### Examples

```rust,ignore-wasm
use std::ptr::null_mut;
use std::sync::atomic::{AtomicPtr, Ordering};

let mut some_ptrs = [null_mut::<String>(); 10];
let a = &*AtomicPtr::from_mut_slice(&mut some_ptrs);
std::thread::scope(|s| {
    for i in 0..a.len() {
        s.spawn(move || {
            let name = Box::new(format!("thread{i}"));
            a[i].store(Box::into_raw(name), Ordering::Relaxed);
        });
    }
});
for p in some_ptrs {
    assert!(!p.is_null());
    let name = unsafe { Box::from_raw(p) };
    println!("Hello, {name}!");
}
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L1763).
