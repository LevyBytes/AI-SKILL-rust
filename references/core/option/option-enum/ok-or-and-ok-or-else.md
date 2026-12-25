# `Option`: turning it into a `Result` with `ok_or` and `ok_or_else`

## `ok_or`

```rust
pub fn ok_or<E>(self, err: E) -> Result<T, E>
```

`impl<T> Option<T>`. Stable since 1.0.0; const is nightly-only: `const_option_ops`.

Transforms the `Option<T>` into a [`Result<T, E>`](../../result/result-enum/result-enum.md), mapping [`Some(v)`](option-enum.md) to
[`Ok(v)`](../../result/result-enum/result-enum.md) and [`None`](option-enum.md) to [`Err(err)`](../../result/result-enum/result-enum.md).

Arguments passed to `ok_or` are eagerly evaluated; if you are passing the
result of a function call, it is recommended to use [`ok_or_else`](#ok_or_else), which is
lazily evaluated.

### Examples

```rust
let x = Some("foo");
assert_eq!(x.ok_or(0), Ok("foo"));

let x: Option<&str> = None;
assert_eq!(x.ok_or(0), Err(0));
```

## `ok_or_else`

```rust
pub fn ok_or_else<E, F>(self, err: F) -> Result<T, E>
where
    F: FnOnce() -> E,
```

`impl<T> Option<T>`. Stable since 1.0.0; const is nightly-only: `const_option_ops`.

Transforms the `Option<T>` into a [`Result<T, E>`](../../result/result-enum/result-enum.md), mapping [`Some(v)`](option-enum.md) to
[`Ok(v)`](../../result/result-enum/result-enum.md) and [`None`](option-enum.md) to [`Err(err())`](../../result/result-enum/result-enum.md).

### Examples

```rust
let x = Some("foo");
assert_eq!(x.ok_or_else(|| 0), Ok("foo"));

let x: Option<&str> = None;
assert_eq!(x.ok_or_else(|| 0), Err(0));
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L1335).
