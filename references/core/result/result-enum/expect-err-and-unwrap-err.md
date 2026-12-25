# `Result`: `expect_err` and `unwrap_err`

## `expect_err`

```rust
pub fn expect_err(self, msg: &str) -> E
where
    T: Debug,
```

`impl<T, E> Result<T, E>`. Stable since 1.17.0.

Returns the contained [`Err`](result-enum.md) value, consuming the `self` value.

### Panics

Panics if the value is an [`Ok`](result-enum.md), with a panic message including the
passed message, and the content of the [`Ok`](result-enum.md).

### Examples

```rust,should_panic
let x: Result<u32, &str> = Ok(10);
x.expect_err("Testing expect_err"); // panics with `Testing expect_err: 10`
```

## `unwrap_err`

```rust
pub fn unwrap_err(self) -> E
where
    T: Debug,
```

`impl<T, E> Result<T, E>`. Stable since 1.0.0.

Returns the contained [`Err`](result-enum.md) value, consuming the `self` value.

### Panics

Panics if the value is an [`Ok`](result-enum.md), with a custom panic message provided
by the [`Ok`](result-enum.md)'s value.

### Examples

```rust,should_panic
let x: Result<u32, &str> = Ok(2);
x.unwrap_err(); // panics with `2`
```

```rust
let x: Result<u32, &str> = Err("emergency failure");
assert_eq!(x.unwrap_err(), "emergency failure");
```

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs#L1292).
