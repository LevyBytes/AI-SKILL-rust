# `std::panic::AssertUnwindSafe` struct

```rust
pub struct AssertUnwindSafe<T>(pub T);
```

`std::panic::AssertUnwindSafe`, also `core::panic::AssertUnwindSafe`. Stable since 1.9.0.

A simple wrapper around a type to assert that it is unwind safe.

When using [`catch_unwind`](../../std/panic/catch-unwind-function.md) it may be the case that some of the closed over
variables are not unwind safe. For example if `&mut T` is captured the
compiler will generate a warning indicating that it is not unwind safe. It
might not be the case, however, that this is actually a problem due to the
specific usage of [`catch_unwind`](../../std/panic/catch-unwind-function.md) if unwind safety is specifically taken into
account. This wrapper struct is useful for a quick and lightweight
annotation that a variable is indeed unwind safe.

## Examples

One way to use `AssertUnwindSafe` is to assert that the entire closure
itself is unwind safe, bypassing all checks for all variables:

```rust
use std::panic::{self, AssertUnwindSafe};

let mut variable = 4;

// This code will not compile because the closure captures `&mut variable`
// which is not considered unwind safe by default.

// panic::catch_unwind(|| {
//     variable += 3;
// });

// This, however, will compile due to the `AssertUnwindSafe` wrapper
let result = panic::catch_unwind(AssertUnwindSafe(|| {
    variable += 3;
}));
// ...
```

Wrapping the entire closure amounts to a blanket assertion that all captured
variables are unwind safe. This has the downside that if new captures are
added in the future, they will also be considered unwind safe. Therefore,
you may prefer to just wrap individual captures, as shown below. This is
more annotation, but it ensures that if a new capture is added which is not
unwind safe, you will get a compilation error at that time, which will
allow you to consider whether that new capture in fact represent a bug or
not.

```rust
use std::panic::{self, AssertUnwindSafe};

let mut variable = 4;
let other_capture = 3;

let result = {
    let mut wrapper = AssertUnwindSafe(&mut variable);
    panic::catch_unwind(move || {
        **wrapper += other_capture;
    })
};
// ...
```

## `From<T>` for `AssertUnwindSafe<T>`

```rust
impl<T> From<T> for AssertUnwindSafe<T> where T: UnwindSafe
```

Stable since 1.96.0.

If a value's type is already `UnwindSafe`,
wrapping it in `AssertUnwindSafe` is never incorrect.

## Trait implementations

```rust
impl<T> UnwindSafe for AssertUnwindSafe<T>
impl<T> RefUnwindSafe for AssertUnwindSafe<T>
impl<T> Deref for AssertUnwindSafe<T>
impl<T> DerefMut for AssertUnwindSafe<T>
impl<R, F: FnOnce() -> R> FnOnce() for AssertUnwindSafe<F>
impl<T: Debug> Debug for AssertUnwindSafe<T>
impl<T: Default> Default for AssertUnwindSafe<T>
impl<F: Future> Future for AssertUnwindSafe<F>
impl<S: AsyncIterator> AsyncIterator for AssertUnwindSafe<S>
impl<T> From<T> for AssertUnwindSafe<T> where T: UnwindSafe
```

Source: [`unwind_safe.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/panic/unwind_safe.rs#L171).
