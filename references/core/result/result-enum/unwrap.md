# `Result`: `unwrap`

```rust
pub fn unwrap(self) -> T
where
    E: Debug,
```

`impl<T, E> Result<T, E>`. Stable since 1.0.0.

Returns the contained [`Ok`](result-enum.md) value, consuming the `self` value.

Because this function may panic, its use is generally discouraged.
Panics are meant for unrecoverable errors, and
[may abort the entire program](../../../book/error-handling/unwinding-aborting-and-calling-panic.md).

Instead, prefer to use [the `?` (try) operator](../../../book/error-handling/propagating-errors-with-the-operator.md), or pattern matching
to handle the [`Err`](result-enum.md) case explicitly, or call [`unwrap_or`](unwrap-with-a-default.md#unwrap_or),
[`unwrap_or_else`](unwrap-with-a-default.md#unwrap_or_else), or [`unwrap_or_default`](unwrap-with-a-default.md#unwrap_or_default).

## Panics

Panics if the value is an [`Err`](result-enum.md), with a panic message provided by the
[`Err`](result-enum.md)'s value.

## Examples

Basic usage:

```rust
let x: Result<u32, &str> = Ok(2);
assert_eq!(x.unwrap(), 2);
```

```rust,should_panic
let x: Result<u32, &str> = Err("emergency failure");
x.unwrap(); // panics with `emergency failure`
```

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs#L1226).
