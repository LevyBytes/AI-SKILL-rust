# `UnsafeCell`: `new`, `Default`, `From` and `into_inner`

## `new`

```rust
pub const fn new(value: T) -> UnsafeCell<T>
```

`impl<T> UnsafeCell<T>`. Stable since 1.0.0; const since 1.32.0.

Constructs a new instance of `UnsafeCell` which will wrap the specified
value.

All access to the inner value through `&UnsafeCell<T>` requires `unsafe` code.

### Examples

```rust
use std::cell::UnsafeCell;

let uc = UnsafeCell::new(5);
```

## `into_inner`

```rust
pub const fn into_inner(self) -> T
```

`impl<T> UnsafeCell<T>`. Stable since 1.0.0; const since 1.83.0.

Unwraps the value, consuming the cell.

### Examples

```rust
use std::cell::UnsafeCell;

let uc = UnsafeCell::new(5);

let five = uc.into_inner();
```

## `Default` for `UnsafeCell<T>`

```rust
impl<T: Default> Default for UnsafeCell<T> {
    fn default() -> UnsafeCell<T>;
}
```

Stable since 1.10.0; const is nightly-only: `const_default`.

Creates an `UnsafeCell`, with the `Default` value for T.

## `From<T>` for `UnsafeCell<T>`

```rust
impl<T> From<T> for UnsafeCell<T> {
    fn from(t: T) -> UnsafeCell<T>;
}
```

Stable since 1.12.0; const is nightly-only: `const_convert`.

Creates a new `UnsafeCell<T>` containing the given value.

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L2334).
