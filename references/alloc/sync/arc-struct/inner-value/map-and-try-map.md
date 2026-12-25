# `Arc`: transforming the value with `map` and `try_map`

## `map`

```rust
pub fn map<U>(this: Self, f: impl FnOnce(&T) -> U) -> Arc<U, A>
```

`impl<T, A: Allocator> Arc<T, A>`. Stable since 1.100.0.

Maps the value in an `Arc`, reusing the allocation if possible.

`f` is called on a reference to the value in the `Arc`, and the result is returned, also in
an `Arc`.

Note: this is an associated function, which means that you have
to call it as `Arc::map(a, f)` instead of `r.map(a)`. This
is so that there is no conflict with a method on the inner type.

### Examples

```rust
use std::sync::Arc;

let r = Arc::new(7);
let new = Arc::map(r, |i| i + 7);
assert_eq!(*new, 14);
```

## `try_map`

```rust
pub fn try_map<R>(
    this: Self,
    f: impl FnOnce(&T) -> R,
) -> <R::Residual as Residual<Arc<R::Output, A>>>::TryType
where
    R: Try,
    R::Residual: Residual<Arc<R::Output, A>>,
```

`impl<T, A: Allocator> Arc<T, A>`. Nightly-only: `smart_pointer_try_map`.

Attempts to map the value in an `Arc`, reusing the allocation if possible.

`f` is called on a reference to the value in the `Arc`, and if the operation succeeds, the
result is returned, also in an `Arc`.

Note: this is an associated function, which means that you have
to call it as `Arc::try_map(a, f)` instead of `a.try_map(f)`. This
is so that there is no conflict with a method on the inner type.

### Examples

```rust
#![feature(smart_pointer_try_map)]

use std::sync::Arc;

let b = Arc::new(7);
let new = Arc::try_map(b, |&i| u32::try_from(i)).unwrap();
assert_eq!(*new, 7);
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L1224).
