# `Result`: `is_ok` and `is_err`

## `is_ok`

```rust
#[must_use = "if you intended to assert that this is ok, consider `.unwrap()` instead"]
pub const fn is_ok(&self) -> bool
```

`impl<T, E> Result<T, E>`. Stable since 1.0.0; const since 1.48.0.

Returns `true` if the result is [`Ok`](result-enum.md).

### Examples

```rust
let x: Result<i32, &str> = Ok(-3);
assert_eq!(x.is_ok(), true);

let x: Result<i32, &str> = Err("Some error message");
assert_eq!(x.is_ok(), false);
```

## `is_err`

```rust
#[must_use = "if you intended to assert that this is err, consider `.unwrap_err()` instead"]
pub const fn is_err(&self) -> bool
```

`impl<T, E> Result<T, E>`. Stable since 1.0.0; const since 1.48.0.

Returns `true` if the result is [`Err`](result-enum.md).

### Examples

```rust
let x: Result<i32, &str> = Ok(-3);
assert_eq!(x.is_err(), false);

let x: Result<i32, &str> = Err("Some error message");
assert_eq!(x.is_err(), true);
```

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs#L594).
