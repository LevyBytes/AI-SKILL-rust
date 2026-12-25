# `Result`: `into_ok` and `into_err`

## `into_ok`

```rust
pub const fn into_ok(self) -> T
where
    E: Into<!>,
```

`impl<T, E> Result<T, E>`. Nightly-only: `unwrap_infallible`; const is nightly-only: `const_convert`.

Returns the contained [`Ok`](result-enum.md) value, but never panics.

Unlike [`unwrap`](unwrap.md), this method is known to never panic on the
result types it is implemented for. Therefore, it can be used
instead of `unwrap` as a maintainability safeguard that will fail
to compile if the error type of the `Result` is later changed
to an error that can actually occur.

### Examples

```rust
# #![feature(unwrap_infallible)]

fn only_good_news() -> Result<String, !> {
    Ok("this is fine".into())
}

let s: String = only_good_news().into_ok();
println!("{s}");
```

## `into_err`

```rust
pub const fn into_err(self) -> E
where
    T: Into<!>,
```

`impl<T, E> Result<T, E>`. Nightly-only: `unwrap_infallible`; const is nightly-only: `const_convert`.

Returns the contained [`Err`](result-enum.md) value, but never panics.

Unlike [`unwrap_err`](expect-err-and-unwrap-err.md#unwrap_err), this method is known to never panic on the
result types it is implemented for. Therefore, it can be used
instead of `unwrap_err` as a maintainability safeguard that will fail
to compile if the ok type of the `Result` is later changed
to a type that can actually occur.

### Examples

```rust
# #![feature(unwrap_infallible)]

fn only_bad_news() -> Result<!, String> {
    Err("Oops, it failed".into())
}

let error: String = only_bad_news().into_err();
println!("{error}");
```

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs#L1359).
