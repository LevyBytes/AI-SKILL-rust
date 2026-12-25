# `LazyCell`: creating with `new`, `Default` and `From`

## `new`

```rust
pub const fn new(f: F) -> LazyCell<T, F>
```

`impl<T, F: FnOnce() -> T> LazyCell<T, F>`. Stable since 1.80.0; const since 1.80.0.

Creates a new lazy value with the given initializing function.

### Examples

```rust
use std::cell::LazyCell;

let hello = "Hello, World!".to_string();

let lazy = LazyCell::new(|| hello.to_uppercase());

assert_eq!(&*lazy, "HELLO, WORLD!");
```

## `Default` for `LazyCell<T>`

```rust
impl<T: Default> Default for LazyCell<T> {
    fn default() -> LazyCell<T>;
}
```

Stable since 1.80.0; const is nightly-only: `const_default`.

Creates a new lazy value using `Default` as the initializing function.

## `From<T>` for `LazyCell<T, F>`

```rust
impl<T, F> From<T> for LazyCell<T, F> {
    fn from(value: T) -> Self;
}
```

Stable since 1.96.0.

Constructs a `LazyCell` that starts already initialized
with the provided value.

Source: [`lazy.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell/lazy.rs#L75).
