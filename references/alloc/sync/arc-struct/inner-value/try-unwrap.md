# `Arc`: `try_unwrap`

```rust
pub fn try_unwrap(this: Self) -> Result<T, Self>
```

`impl<T, A: Allocator> Arc<T, A>`. Stable since 1.4.0.

Returns the inner value, if the `Arc` has exactly one strong reference.

Otherwise, an [`Err`](../../../../core/result/result-enum/result-enum.md) is returned with the same `Arc` that was
passed in.

This will succeed even if there are outstanding weak references.

It is strongly recommended to use [`Arc::into_inner`](into-inner.md) instead if you don't
keep the `Arc` in the [`Err`](../../../../core/result/result-enum/result-enum.md) case.
Immediately dropping the [`Err`](../../../../core/result/result-enum/result-enum.md)-value, as the expression
`Arc::try_unwrap(this).ok()` does, can cause the strong count to
drop to zero and the inner value of the `Arc` to be dropped.
For instance, if two threads execute such an expression in parallel,
there is a race condition without the possibility of unsafety:
The threads could first both check whether they own the last instance
in `Arc::try_unwrap`, determine that they both do not, and then both
discard and drop their instance in the call to [`ok`](../../../../core/result/result-enum/ok-and-err.md).
In this scenario, the value inside the `Arc` is safely destroyed
by exactly one of the threads, but neither thread will ever be able
to use the value.

## Examples

```rust
use std::sync::Arc;

let x = Arc::new(3);
assert_eq!(Arc::try_unwrap(x), Ok(3));

let x = Arc::new(4);
let _y = Arc::clone(&x);
assert_eq!(*Arc::try_unwrap(x).unwrap_err(), 4);
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L1058).
