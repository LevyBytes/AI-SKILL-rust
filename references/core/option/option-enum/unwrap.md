# `Option`: `unwrap`

```rust
pub const fn unwrap(self) -> T
```

`impl<T> Option<T>`. Stable since 1.0.0; const since 1.83.0.

Returns the contained [`Some`](option-enum.md) value, consuming the `self` value.

Because this function may panic, its use is generally discouraged.
Panics are meant for unrecoverable errors, and
[may abort the entire program](../../../book/error-handling/unwinding-aborting-and-calling-panic.md).

Instead, prefer to use pattern matching and handle the [`None`](option-enum.md)
case explicitly, or call [`unwrap_or`](unwrap-with-a-default.md#unwrap_or), [`unwrap_or_else`](unwrap-with-a-default.md#unwrap_or_else), or
[`unwrap_or_default`](unwrap-with-a-default.md#unwrap_or_default). In functions returning `Option`, you can use
[the `?` (try) operator](../../../book/error-handling/functions-where-can-be-used.md).

## Panics

Panics if the self value equals [`None`](option-enum.md).

## Examples

```rust
let x = Some("air");
assert_eq!(x.unwrap(), "air");
```

```rust,should_panic
let x: Option<&str> = None;
assert_eq!(x.unwrap(), "air"); // fails
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L1013).
