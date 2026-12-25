# `Arc`: `into_inner`

```rust
pub fn into_inner(this: Self) -> Option<T>
```

`impl<T, A: Allocator> Arc<T, A>`. Stable since 1.70.0.

Returns the inner value, if the `Arc` has exactly one strong reference.

Otherwise, [`None`](../../../../core/option/option-enum/option-enum.md) is returned and the `Arc` is dropped.

This will succeed even if there are outstanding weak references.

If `Arc::into_inner` is called on every clone of this `Arc`,
it is guaranteed that exactly one of the calls returns the inner value.
This means in particular that the inner value is not dropped.

[`Arc::try_unwrap`](try-unwrap.md) is conceptually similar to `Arc::into_inner`, but it
is meant for different use-cases. If used as a direct replacement
for `Arc::into_inner` anyway, such as with the expression
[`Arc::try_unwrap(this).ok()`](try-unwrap.md), then it does
**not** give the same guarantee as described in the previous paragraph.
For more information, see the examples below and read the documentation
of [`Arc::try_unwrap`](try-unwrap.md).

## Examples

Minimal example demonstrating the guarantee that `Arc::into_inner` gives.

```rust
use std::sync::Arc;

let x = Arc::new(3);
let y = Arc::clone(&x);

// Two threads calling `Arc::into_inner` on both clones of an `Arc`:
let x_thread = std::thread::spawn(|| Arc::into_inner(x));
let y_thread = std::thread::spawn(|| Arc::into_inner(y));

let x_inner_value = x_thread.join().unwrap();
let y_inner_value = y_thread.join().unwrap();

// One of the threads is guaranteed to receive the inner value:
assert!(matches!(
    (x_inner_value, y_inner_value),
    (None, Some(3)) | (Some(3), None)
));
// The result could also be `(None, None)` if the threads called
// `Arc::try_unwrap(x).ok()` and `Arc::try_unwrap(y).ok()` instead.
```

A more practical example demonstrating the need for `Arc::into_inner`:

The full example is in [into-inner-example.rs](../../../../../assets/alloc/into-inner-example.rs), 50 lines.

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L1177).
