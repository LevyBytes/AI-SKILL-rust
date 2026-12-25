# `Result`: turning it into an `Option` with `ok` and `err`

## `ok`

```rust
pub fn ok(self) -> Option<T>
```

`impl<T, E> Result<T, E>`. Stable since 1.0.0; const is nightly-only: `const_result_trait_fn`.

Converts from `Result<T, E>` to [`Option<T>`](../../option/option-enum/option-enum.md).

Converts `self` into an [`Option<T>`](../../option/option-enum/option-enum.md), consuming `self`,
and converting the error to `None`, if any.

### Examples

```rust
let x: Result<u32, &str> = Ok(2);
assert_eq!(x.ok(), Some(2));

let x: Result<u32, &str> = Err("Nothing here");
assert_eq!(x.ok(), None);
```

## `err`

```rust
pub fn err(self) -> Option<E>
```

`impl<T, E> Result<T, E>`. Stable since 1.0.0; const is nightly-only: `const_result_trait_fn`.

Converts from `Result<T, E>` to [`Option<E>`](../../option/option-enum/option-enum.md).

Converts `self` into an [`Option<E>`](../../option/option-enum/option-enum.md), consuming `self`,
and discarding the success value, if any.

### Examples

```rust
let x: Result<u32, &str> = Ok(2);
assert_eq!(x.err(), None);

let x: Result<u32, &str> = Err("Nothing here");
assert_eq!(x.err(), Some("Nothing here"));
```

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs#L709).
