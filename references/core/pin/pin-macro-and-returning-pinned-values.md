# `std::pin::pin`: why the pinned value cannot leave its block

## Remarks

Precisely because a value is pinned to local storage, the resulting [`Pin<&mut T>`](pin-struct/pin-struct.md)
reference ends up borrowing a local tied to that block: it can't escape it.

The following, for instance, fails to compile:

```rust,compile_fail
use core::pin::{pin, Pin};
# use core::{marker::PhantomPinned as Foo, mem::drop as stuff};

let x: Pin<&mut Foo> = {
    let x: Pin<&mut Foo> = pin!(Foo { /* … */ });
    x
}; // <- Foo is dropped
stuff(x); // Error: use of dropped value
```

Error message

```console
error[E0716]: temporary value dropped while borrowed
  --> src/main.rs:9:28
   |
8  | let x: Pin<&mut Foo> = {
   |     - borrow later stored here
9  |     let x: Pin<&mut Foo> = pin!(Foo { /* … */ });
   |                            ^^^^^^^^^^^^^^^^^^^^^ creates a temporary value which is freed while still in use
10 |     x
11 | }; // <- Foo is dropped
   | - temporary value is freed at the end of this statement
   |
   = note: consider using a `let` binding to create a longer lived value
```

This makes [`pin!`](pin-macro.md) **unsuitable to pin values when intending to _return_ them**. Instead, the
value is expected to be passed around _unpinned_ until the point where it is to be consumed,
where it is then useful and even sensible to pin the value locally using [`pin!`](pin-macro.md).

If you really need to return a pinned value, consider using [`Box::pin`](../../alloc/boxed/box-struct/construction/pin-pin-in-and-into-pin.md#pin) instead.

On the other hand, local pinning using [`pin!`](pin-macro.md) is likely to be cheaper than
pinning into a fresh heap allocation using [`Box::pin`](../../alloc/boxed/box-struct/construction/pin-pin-in-and-into-pin.md#pin). Moreover, by virtue of not
requiring an allocator, [`pin!`](pin-macro.md) is the main non-`unsafe` `#![no_std]`-compatible [`Pin`](pin-struct/pin-struct.md)
constructor.

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs#L2145).
