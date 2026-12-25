# `std::mem`: `forget` and `forget_unsized`

## `std::mem::forget` function

```rust
pub const fn forget<T>(t: T)
```

`std::mem::forget`, also `core::mem::forget`. Stable since 1.0.0; const since 1.46.0.

Takes ownership and "forgets" about the value **without running its destructor**.

Any resources the value manages, such as heap memory or a file handle, will linger
forever in an unreachable state. However, it does not guarantee that pointers
to this memory will remain valid.

* If you want to leak memory, see [`Box::leak`](../../alloc/boxed/box-struct/raw-pointers/leak.md).
* If you want to obtain a raw pointer to the memory, see [`Box::into_raw`](../../alloc/boxed/box-struct/raw-pointers/into-raw.md).
* If you want to dispose of a value properly, running its destructor, see
  [`mem::drop`](drop-function.md).

### Safety

`forget` is not marked as `unsafe`, because Rust's safety guarantees
do not include a guarantee that destructors will always run. For example,
a program can create a reference cycle using [`Rc`](../../alloc/rc/rc-struct/rc-struct.md), or call
[`process::exit`](../../std/process/exit-function.md) to exit without running destructors. Thus, allowing
`mem::forget` from safe code does not fundamentally change Rust's safety
guarantees.

That said, leaking resources such as memory or I/O objects is usually undesirable.
The need comes up in some specialized use cases for FFI or unsafe code, but even
then, [`ManuallyDrop`](manually-drop-struct/manually-drop-struct.md) is typically preferred.

Because forgetting a value is allowed, any `unsafe` code you write must
allow for this possibility. You cannot return a value and expect that the
caller will necessarily run the value's destructor.

### Examples

The canonical safe use of `mem::forget` is to circumvent a value's destructor
implemented by the `Drop` trait. For example, this will leak a `File`, i.e. reclaim
the space taken by the variable but never close the underlying system resource:

```rust,no_run
use std::mem;
use std::fs::File;

let file = File::open("foo.txt").unwrap();
mem::forget(file);
```

This is useful when the ownership of the underlying resource was previously
transferred to code outside of Rust, for example by transmitting the raw
file descriptor to C code.

## `forget_unsized`

```rust
pub fn forget_unsized<T: ?Sized>(t: T)
```

`std::mem::forget_unsized`, also `core::mem::forget_unsized`. Nightly-only: `forget_unsized`.

Like `forget`, but also accepts unsized values.

While Rust does not permit unsized locals since its removal in [#111942](https://github.com/rust-lang/rust/issues/111942) it is
still possible to call functions with unsized values from a function argument
or place expression.

```rust
#![feature(unsized_fn_params, forget_unsized)]
#![allow(internal_features)]

use std::mem::forget_unsized;

pub fn in_place() {
    forget_unsized(*Box::<str>::from("str"));
}

pub fn param(x: str) {
    forget_unsized(x);
}
```

This works because the compiler will alter these functions to pass the parameter
by reference instead. This trick is necessary to support `Box<dyn FnOnce()>: FnOnce()`.
See [#68304](https://github.com/rust-lang/rust/issues/68304) and [#71170](https://github.com/rust-lang/rust/pull/71170) for more information.

Source: [`mem`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/mod.rs#L191).
