# `std::cell::UnsafeCell` struct, with safe and unsafe usage examples

## `std::cell::UnsafeCell` struct

```rust
#[repr(transparent)]
pub struct UnsafeCell<T: ?Sized> { /* private fields */ }
```

`std::cell::UnsafeCell`, also `core::cell::UnsafeCell`.

Stable since 1.0.0.

The core primitive for interior mutability in Rust.

If you have a reference `&T`, then normally in Rust the compiler performs optimizations based on
the knowledge that `&T` points to immutable data. Mutating that data, for example through an
alias or by transmuting a `&T` into a `&mut T`, is considered undefined behavior.
`UnsafeCell<T>` opts-out of the immutability guarantee for `&T`: a shared reference
`&UnsafeCell<T>` may point to data that is being mutated. This is called "interior mutability".

All other types that allow internal mutability, such as [`Cell<T>`](../cell-struct/cell-struct.md) and [`RefCell<T>`](../ref-cell-struct/ref-cell-struct.md), internally
use `UnsafeCell` to wrap their data.

Note that only the immutability guarantee for shared references is affected by `UnsafeCell`. The
uniqueness guarantee for mutable references is unaffected. As explained below, for the duration
of the lifetime of an `&mut`, no other reference may exist and no pointer may be used to access
that memory; this applies even with `UnsafeCell<T>`.

`UnsafeCell` does nothing to avoid data races; they are still undefined behavior. If multiple
threads have access to the same `UnsafeCell`, they must follow the usual rules of the
[[concurrent memory model](../../sync/atomic/memory-model-for-atomic-accesses.md#memory-model-for-atomic-accesses)]: conflicting non-synchronized accesses must be done via the APIs in
[`core::sync::atomic`](../../sync/atomic/atomic-module.md).

The `UnsafeCell` API itself is technically very simple: [`.get()`](get-and-raw-get.md#get) gives you a raw pointer
`*mut T` to its contents. It is up to _you_ as the abstraction designer to use that raw pointer
correctly.

## Examples

Here is an example showcasing how to soundly mutate the contents of an `UnsafeCell<_>` despite
there being multiple references aliasing the cell:

```rust
use std::cell::UnsafeCell;

let x: UnsafeCell<i32> = 42.into();
// Get multiple / concurrent / shared references to the same `x`.
let (p1, p2): (&UnsafeCell<i32>, &UnsafeCell<i32>) = (&x, &x);

unsafe {
    // SAFETY: within this scope there are no other references to `x`'s contents,
    // so ours is effectively unique.
    let p1_exclusive: &mut i32 = &mut *p1.get(); // -- borrow --+
    *p1_exclusive += 27; //                                     |
} // <---------- cannot go beyond this point -------------------+

unsafe {
    // SAFETY: within this scope nobody expects to have exclusive access to `x`'s contents,
    // so we can have multiple shared accesses concurrently.
    let p2_shared: &i32 = &*p2.get();
    assert_eq!(*p2_shared, 42 + 27);
    let p1_shared: &i32 = &*p1.get();
    assert_eq!(*p1_shared, *p2_shared);
}
```

The following example showcases the fact that exclusive access to an `UnsafeCell<T>`
implies exclusive access to its `T`:

```rust
#![forbid(unsafe_code)]
// with exclusive accesses, `UnsafeCell` is a transparent no-op wrapper, so no need for
// `unsafe` here.
use std::cell::UnsafeCell;

let mut x: UnsafeCell<i32> = 42.into();

// Get a compile-time-checked unique reference to `x`.
let p_unique: &mut UnsafeCell<i32> = &mut x;
// With an exclusive reference, we can mutate the contents for free.
*p_unique.get_mut() = 0;
// Or, equivalently:
x = UnsafeCell::new(0);

// When we own the value, we can extract the contents for free.
let contents: i32 = x.into_inner();
assert_eq!(contents, 0);
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L2311).
