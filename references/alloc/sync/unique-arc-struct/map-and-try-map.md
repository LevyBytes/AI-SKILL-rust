# `UniqueArc`: transforming the value with `map` and `try_map`

## `map`

```rust
pub fn map<U>(this: Self, f: impl FnOnce(T) -> U) -> UniqueArc<U, A>
```

`impl<T, A: Allocator> UniqueArc<T, A>`. Nightly-only: `unique_rc_arc`.

Maps the value in a `UniqueArc`, reusing the allocation if possible.

`f` is called on a reference to the value in the `UniqueArc`, and the result is returned,
also in a `UniqueArc`.

Note: this is an associated function, which means that you have
to call it as `UniqueArc::map(u, f)` instead of `u.map(f)`. This
is so that there is no conflict with a method on the inner type.

### Examples

```rust
#![feature(unique_rc_arc)]

use std::sync::UniqueArc;

let r = UniqueArc::new(7);
let new = UniqueArc::map(r, |i| i + 7);
assert_eq!(*new, 14);
```

## `try_map`

```rust
pub fn try_map<R>(
    this: Self,
    f: impl FnOnce(T) -> R,
) -> <R::Residual as Residual<UniqueArc<R::Output, A>>>::TryType
where
    R: Try,
    R::Residual: Residual<UniqueArc<R::Output, A>>,
```

`impl<T, A: Allocator> UniqueArc<T, A>`. Nightly-only: `smart_pointer_try_map`.

Attempts to map the value in a `UniqueArc`, reusing the allocation if possible.

`f` is called on a reference to the value in the `UniqueArc`, and if the operation succeeds,
the result is returned, also in a `UniqueArc`.

Note: this is an associated function, which means that you have
to call it as `UniqueArc::try_map(u, f)` instead of `u.try_map(f)`. This
is so that there is no conflict with a method on the inner type.

### Examples

```rust
#![feature(smart_pointer_try_map)]
#![feature(unique_rc_arc)]

use std::sync::UniqueArc;

let b = UniqueArc::new(7);
let new = UniqueArc::try_map(b, u32::try_from).unwrap();
assert_eq!(*new, 7);
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L4899).
