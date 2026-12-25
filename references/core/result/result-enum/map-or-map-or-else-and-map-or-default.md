# `Result`: `map_or`, `map_or_else` and `map_or_default`

## `map_or`

```rust
#[must_use = "if you don't need the returned value, use `if let` instead"]
pub fn map_or<U, F>(self, default: U, f: F) -> U
where
    F: FnOnce(T) -> U,
```

`impl<T, E> Result<T, E>`. Stable since 1.41.0; const is nightly-only: `const_result_trait_fn`.

Returns the provided default (if [`Err`](result-enum.md)), or
applies a function to the contained value (if [`Ok`](result-enum.md)).

Arguments passed to `map_or` are eagerly evaluated; if you are passing
the result of a function call, it is recommended to use [`map_or_else`](#map_or_else),
which is lazily evaluated.

### Examples

```rust
let x: Result<_, &str> = Ok("foo");
assert_eq!(x.map_or(42, |v| v.len()), 3);

let x: Result<&str, _> = Err("bar");
assert_eq!(x.map_or(42, |v| v.len()), 42);
```

## `map_or_else`

```rust
pub fn map_or_else<U, D, F>(self, default: D, f: F) -> U
where
    D: FnOnce(E) -> U,
    F: FnOnce(T) -> U,
```

`impl<T, E> Result<T, E>`. Stable since 1.41.0; const is nightly-only: `const_result_trait_fn`.

Maps a `Result<T, E>` to `U` by applying fallback function `default` to
a contained [`Err`](result-enum.md) value, or function `f` to a contained [`Ok`](result-enum.md) value.

This function can be used to unpack a successful result
while handling an error.

### Examples

```rust
let k = 21;

let x : Result<_, &str> = Ok("foo");
assert_eq!(x.map_or_else(|e| k * 2, |v| v.len()), 3);

let x : Result<&str, _> = Err("bar");
assert_eq!(x.map_or_else(|e| k * 2, |v| v.len()), 42);
```

## `map_or_default`

```rust
pub fn map_or_default<U, F>(self, f: F) -> U
where
    F: FnOnce(T) -> U,
    U: Default,
```

`impl<T, E> Result<T, E>`. Stable since 1.98.0; const is nightly-only: `const_result_trait_fn`.

Maps a `Result<T, E>` to a `U` by applying function `f` to the contained
value if the result is [`Ok`](result-enum.md), otherwise if [`Err`](result-enum.md), returns the
[default value](../../default-trait/implementing-default.md#default) for the type `U`.

### Examples

```rust
let x: Result<_, &str> = Ok("foo");
let y: Result<&str, _> = Err("bar");

assert_eq!(x.map_or_default(|x| x.len()), 3);
assert_eq!(y.map_or_default(|y| y.len()), 0);
```

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs#L864).
