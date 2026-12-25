# `OnceCell`: creating with `new`, `new_init` and `From`

## `new`

```rust
#[must_use]
pub const fn new() -> OnceCell<T>
```

`impl<T> OnceCell<T>`. Stable since 1.70.0; const since 1.70.0.

Creates a new uninitialized cell.

## `new_init`

```rust
#[must_use]
pub const fn new_init(init_value: T) -> OnceCell<T>
```

`impl<T> OnceCell<T>`. Nightly-only: `once_cell_new_init`.

Creates a new initialized cell.

This is equivalent to `OnceCell::from(value)`, but can be used in
const contexts, unlike the `From` implementation.

### Examples

```rust
#![feature(once_cell_new_init)]
use std::cell::OnceCell;

const CELL: OnceCell<i32> = OnceCell::new_init(1);
assert_eq!(CELL.get(), Some(&1));

let cell = OnceCell::new_init(String::from("kitty"));
assert_eq!(cell.set(String::from("puppy")), Err(String::from("puppy")));
assert_eq!(cell.get(), Some(&"kitty".to_string()));
```

## `From<T>` for `OnceCell<T>`

```rust
impl<T> From<T> for OnceCell<T> {
    fn from(value: T) -> Self;
}
```

Stable since 1.70.0; const is nightly-only: `const_convert`.

Creates a new `OnceCell<T>` which already contains the given `value`.

Source: [`once.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell/once.rs#L46).
