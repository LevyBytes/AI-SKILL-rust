# `LazyLock`: `new`, `Default` and `From`

## `new`

```rust
pub const fn new(f: F) -> LazyLock<T, F>
```

`impl<T, F: FnOnce() -> T> LazyLock<T, F>`. Stable since 1.80.0; const since 1.80.0.

Creates a new lazy value with the given initializing function.

### Examples

```rust
use std::sync::LazyLock;

let hello = "Hello, World!".to_string();

let lazy = LazyLock::new(|| hello.to_uppercase());

assert_eq!(&*lazy, "HELLO, WORLD!");
```

## `Default` for `LazyLock<T>`

```rust
impl<T: Default> Default for LazyLock<T> {
    fn default() -> LazyLock<T>;
}
```

Stable since 1.80.0; const is nightly-only: `const_default`.

Creates a new lazy value using `Default` as the initializing function.

## `From<T>` for `LazyLock<T, F>`

```rust
impl<T, F> From<T> for LazyLock<T, F> {
    fn from(value: T) -> Self;
}
```

Stable since 1.96.0.

Constructs a `LazyLock` that starts already initialized
with the provided value.

Source: [`lazy_lock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/lazy_lock.rs#L104).
