# `Result`: `map_err`

```rust
pub fn map_err<F, O>(self, op: O) -> Result<T, F>
where
    O: FnOnce(E) -> F,
```

`impl<T, E> Result<T, E>`. Stable since 1.0.0; const is nightly-only: `const_result_trait_fn`.

Maps a `Result<T, E>` to `Result<T, F>` by applying a function to a
contained [`Err`](result-enum.md) value, leaving an [`Ok`](result-enum.md) value untouched.

This function can be used to pass through a successful result while handling
an error.

## Examples

```rust
fn stringify(x: u32) -> String { format!("error code: {x}") }

let x: Result<u32, u32> = Ok(2);
assert_eq!(x.map_err(stringify), Ok(2));

let x: Result<u32, u32> = Err(13);
assert_eq!(x.map_err(stringify), Err("error code: 13".to_string()));
```

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs#L961).
