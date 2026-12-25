# `Result`: `unwrap_unchecked` and `unwrap_err_unchecked`

## `unwrap_unchecked`

```rust
pub unsafe fn unwrap_unchecked(self) -> T
```

`impl<T, E> Result<T, E>`. Stable since 1.58.0; const is nightly-only: `const_result_unwrap_unchecked`.

Returns the contained [`Ok`](result-enum.md) value, consuming the `self` value,
without checking that the value is not an [`Err`](result-enum.md).

### Safety

Calling this method on an [`Err`](result-enum.md) is *[undefined behavior](../../../language/unsafety/behavior-considered-undefined.md)*.

### Examples

```rust
let x: Result<u32, &str> = Ok(2);
assert_eq!(unsafe { x.unwrap_unchecked() }, 2);
```

```rust,no_run
let x: Result<u32, &str> = Err("emergency failure");
unsafe { x.unwrap_unchecked() }; // Undefined behavior!
```

## `unwrap_err_unchecked`

```rust
pub unsafe fn unwrap_err_unchecked(self) -> E
```

`impl<T, E> Result<T, E>`. Stable since 1.58.0; const is nightly-only: `const_result_unwrap_unchecked`.

Returns the contained [`Err`](result-enum.md) value, consuming the `self` value,
without checking that the value is not an [`Ok`](result-enum.md).

### Safety

Calling this method on an [`Ok`](result-enum.md) is *[undefined behavior](../../../language/unsafety/behavior-considered-undefined.md)*.

### Examples

```rust,no_run
let x: Result<u32, &str> = Ok(2);
unsafe { x.unwrap_err_unchecked() }; // Undefined behavior!
```

```rust
let x: Result<u32, &str> = Err("emergency failure");
assert_eq!(unsafe { x.unwrap_err_unchecked() }, "emergency failure");
```

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs#L1647).
