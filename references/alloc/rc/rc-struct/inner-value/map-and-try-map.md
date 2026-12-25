# `Rc`: transforming the value with `map` and `try_map`

## `map`

```rust
pub fn map<U>(this: Self, f: impl FnOnce(&T) -> U) -> Rc<U, A>
```

`impl<T, A: Allocator> Rc<T, A>`. Stable since 1.100.0.

Maps the value in an `Rc`, reusing the allocation if possible.

`f` is called on a reference to the value in the `Rc`, and the result is returned, also in
an `Rc`.

Note: this is an associated function, which means that you have
to call it as `Rc::map(r, f)` instead of `r.map(f)`. This
is so that there is no conflict with a method on the inner type.

### Examples

```rust
use std::rc::Rc;

let r = Rc::new(7);
let new = Rc::map(r, |i| i + 7);
assert_eq!(*new, 14);
```

## `try_map`

```rust
pub fn try_map<R>(
    this: Self,
    f: impl FnOnce(&T) -> R,
) -> <R::Residual as Residual<Rc<R::Output, A>>>::TryType
where
    R: Try,
    R::Residual: Residual<Rc<R::Output, A>>,
```

`impl<T, A: Allocator> Rc<T, A>`. Nightly-only: `smart_pointer_try_map`.

Attempts to map the value in an `Rc`, reusing the allocation if possible.

`f` is called on a reference to the value in the `Rc`, and if the operation succeeds, the
result is returned, also in an `Rc`.

Note: this is an associated function, which means that you have
to call it as `Rc::try_map(r, f)` instead of `r.try_map(f)`. This
is so that there is no conflict with a method on the inner type.

### Examples

```rust
#![feature(smart_pointer_try_map)]

use std::rc::Rc;

let b = Rc::new(7);
let new = Rc::try_map(b, |&i| u32::try_from(i)).unwrap();
assert_eq!(*new, 7);
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L1060).
