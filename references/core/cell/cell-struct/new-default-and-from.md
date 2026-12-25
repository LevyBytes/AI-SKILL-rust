# `Cell`: creating with `new`, `Default` and `From`

## `new`

```rust
pub const fn new(value: T) -> Cell<T>
```

`impl<T> Cell<T>`. Stable since 1.0.0; const since 1.24.0.

Creates a new `Cell` containing the given value.

### Examples

```rust
use std::cell::Cell;

let c = Cell::new(5);
```

## `Default` for `Cell<T>`

```rust
impl<T: Default> Default for Cell<T> {
    fn default() -> Cell<T>;
}
```

Stable since 1.0.0; const is nightly-only: `const_default`.

Creates a `Cell<T>`, with the `Default` value for T.

## `From<T>` for `Cell<T>`

```rust
impl<T> From<T> for Cell<T> {
    fn from(t: T) -> Cell<T>;
}
```

Stable since 1.12.0; const is nightly-only: `const_convert`.

Creates a new `Cell<T>` containing the given value.

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L417).
