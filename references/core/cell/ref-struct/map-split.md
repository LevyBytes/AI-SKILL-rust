# `Ref`: `map_split`

```rust
pub fn map_split<U: ?Sized, V: ?Sized, F>(
    orig: Ref<'b, T>,
    f: F,
) -> (Ref<'b, U>, Ref<'b, V>)
where
    F: FnOnce(&T) -> (&U, &V),
```

`impl<'b, T: ?Sized> Ref<'b, T>`. Stable since 1.35.0.

Splits a `Ref` into multiple `Ref`s for different components of the
borrowed data.

The `RefCell` is already immutably borrowed, so this cannot fail.

This is an associated function that needs to be used as
`Ref::map_split(...)`. A method would interfere with methods of the same
name on the contents of a `RefCell` used through `Deref`.

## Examples

```rust
use std::cell::{Ref, RefCell};

let cell = RefCell::new([1, 2, 3, 4]);
let borrow = cell.borrow();
let (begin, end) = Ref::map_split(borrow, |slice| slice.split_at(2));
assert_eq!(*begin, [1, 2]);
assert_eq!(*end, [3, 4]);
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L1779).
