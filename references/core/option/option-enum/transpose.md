# `Option`: `transpose`

```rust
pub const fn transpose(self) -> Result<Option<T>, E>
```

`impl<T, E> Option<Result<T, E>>`. Stable since 1.33.0; const since 1.83.0.

Transposes an `Option` of a [`Result`](../../result/result-enum/result-enum.md) into a [`Result`](../../result/result-enum/result-enum.md) of an `Option`.

[`Some(Ok(_))`](option-enum.md) is mapped to [`Ok(Some(_))`](../../result/result-enum/result-enum.md),
[`Some(Err(_))`](option-enum.md) is mapped to [`Err(_)`](../../result/result-enum/result-enum.md),
and [`None`](option-enum.md) will be mapped to [`Ok(None)`](../../result/result-enum/result-enum.md).

## Examples

```rust
#[derive(Debug, Eq, PartialEq)]
struct SomeErr;

let x: Option<Result<i32, SomeErr>> = Some(Ok(5));
let y: Result<Option<i32>, SomeErr> = Ok(Some(5));
assert_eq!(x.transpose(), y);
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L2239).
