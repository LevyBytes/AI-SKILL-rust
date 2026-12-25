# `clippy::drain_collect` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.72.0.

Message: calling `.drain(..).collect()` to move all elements into a new collection

## What it does

Checks for calls to `.drain()` that clear the collection, immediately followed by a call to `.collect()`.

> "Collection" in this context refers to any type with a `drain` method:
> `Vec`, `VecDeque`, `BinaryHeap`, `HashSet`,`HashMap`, `String`

## Why is this bad?

Using `mem::take` is faster as it avoids the allocation.
When using `mem::take`, the old collection is replaced with an empty one and ownership of
the old collection is returned.

## Known issues

`mem::take(&mut vec)` is almost equivalent to `vec.drain(..).collect()`, except that
it also moves the **capacity**. The user might have explicitly written it this way
to keep the capacity on the original `Vec`.

## Example

```rust,no_run
fn remove_all(v: &mut Vec<i32>) -> Vec<i32> {
    v.drain(..).collect()
}
```

Use instead:

```rust,no_run
use std::mem;
fn remove_all(v: &mut Vec<i32>) -> Vec<i32> {
    mem::take(v)
}
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L572).
