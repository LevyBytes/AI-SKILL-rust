# `Drop`: the `drop` method, and why it cannot be called directly

## `drop`

```rust
fn drop(&mut self)
```

Provided. Stable since 1.0.0; const is nightly-only: `const_destruct`.

Executes the destructor for this type.

This method is called implicitly when the value goes out of scope,
and cannot be called explicitly (this is compiler error [E0040](../../../error-codes/types-and-expressions/e0040.md)).
However, the [`mem::drop`](../../mem/drop-function.md) function in the prelude can be
used to call the argument's `Drop` implementation.

When this method has been called, `self` has not yet been deallocated.
That only happens after the method is over.
If this wasn't the case, `self` would be a dangling reference.

### Panics

Implementations should generally avoid [`panic!`](../../macros/panic-macro-and-examples.md)ing, because `drop()` may itself be called
during unwinding due to a panic, and if the `drop()` panics in that situation (a “double
panic”), this will likely abort the program. It is possible to check [`panicking()`](../../../std/thread/panicking-function.md) first,
which may be desirable for a `Drop` implementation that is reporting a bug of the kind
“you didn't finish using this before it was dropped”; but most types should simply clean up
their owned allocations or other resources and return normally from `drop()`, regardless of
what state they are in.

Note that even if this panics, the value is considered to be dropped;
you must not cause `drop` to be called again. This is normally automatically
handled by the compiler, but when using unsafe code, can sometimes occur
unintentionally, particularly when using [`ptr::drop_in_place`](../../ptr/drop-in-place-function.md).

## You cannot call `Drop::drop` yourself

Because `Drop::drop` is used to clean up a value, it may be dangerous to use this value after
the method has been called. As `Drop::drop` does not take ownership of its input,
Rust prevents misuse by not allowing you to call `Drop::drop` directly.

In other words, if you tried to explicitly call `Drop::drop` in the above example, you'd get a compiler error.

If you'd like to explicitly call the destructor of a value, [`mem::drop`](../../mem/drop-function.md) can be used instead.

Source: [`drop.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/drop.rs#L243).
