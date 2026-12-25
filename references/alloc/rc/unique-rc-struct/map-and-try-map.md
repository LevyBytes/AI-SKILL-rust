# `UniqueRc`: transforming the value with `map` and `try_map`

## `map`

```rust
pub fn map<U>(this: Self, f: impl FnOnce(T) -> U) -> UniqueRc<U, A>
```

`impl<T, A: Allocator> UniqueRc<T, A>`. Nightly-only: `unique_rc_arc`.

Maps the value in a `UniqueRc`, reusing the allocation if possible.

`f` is called on a reference to the value in the `UniqueRc`, and the result is returned,
also in a `UniqueRc`.

Note: this is an associated function, which means that you have
to call it as `UniqueRc::map(u, f)` instead of `u.map(f)`. This
is so that there is no conflict with a method on the inner type.

### Examples

```rust
#![feature(unique_rc_arc)]

use std::rc::UniqueRc;

let r = UniqueRc::new(7);
let new = UniqueRc::map(r, |i| i + 7);
assert_eq!(*new, 14);
```

## `try_map`

```rust
pub fn try_map<R>(
    this: Self,
    f: impl FnOnce(T) -> R,
) -> <R::Residual as Residual<UniqueRc<R::Output, A>>>::TryType
where
    R: Try,
    R::Residual: Residual<UniqueRc<R::Output, A>>,
```

`impl<T, A: Allocator> UniqueRc<T, A>`. Nightly-only: `smart_pointer_try_map`.

Attempts to map the value in a `UniqueRc`, reusing the allocation if possible.

`f` is called on a reference to the value in the `UniqueRc`, and if the operation succeeds,
the result is returned, also in a `UniqueRc`.

Note: this is an associated function, which means that you have
to call it as `UniqueRc::try_map(u, f)` instead of `u.try_map(f)`. This
is so that there is no conflict with a method on the inner type.

### Examples

```rust
#![feature(smart_pointer_try_map)]
#![feature(unique_rc_arc)]

use std::rc::UniqueRc;

let b = UniqueRc::new(7);
let new = UniqueRc::try_map(b, u32::try_from).unwrap();
assert_eq!(*new, 7);
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L4420).
