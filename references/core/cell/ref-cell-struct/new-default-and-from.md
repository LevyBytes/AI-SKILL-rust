# `RefCell`: creating with `new`, `Default` and `From`

## `new`

```rust
pub const fn new(value: T) -> RefCell<T>
```

`impl<T> RefCell<T>`. Stable since 1.0.0; const since 1.24.0.

Creates a new `RefCell` containing `value`.

### Examples

```rust
use std::cell::RefCell;

let c = RefCell::new(5);
```

## `Default` for `RefCell<T>`

```rust
impl<T: Default> Default for RefCell<T> {
    fn default() -> RefCell<T>;
}
```

Stable since 1.0.0; const is nightly-only: `const_default`.

Creates a `RefCell<T>`, with the `Default` value for T.

## `From<T>` for `RefCell<T>`

```rust
impl<T> From<T> for RefCell<T> {
    fn from(t: T) -> RefCell<T>;
}
```

Stable since 1.12.0; const is nightly-only: `const_convert`.

Creates a new `RefCell<T>` containing the given value.

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L974).
