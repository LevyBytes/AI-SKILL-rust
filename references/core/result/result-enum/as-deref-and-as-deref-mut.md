# `Result`: `as_deref` and `as_deref_mut`

## `as_deref`

```rust
pub fn as_deref(&self) -> Result<&T::Target, &E>
where
    T: Deref,
```

`impl<T, E> Result<T, E>`. Stable since 1.47.0; const is nightly-only: `const_convert`.

Converts from `Result<T, E>` (or `&Result<T, E>`) to `Result<&<T as Deref>::Target, &E>`.

Coerces the [`Ok`](result-enum.md) variant of the original [`Result`](result-enum.md) via [`Deref`](../../ops/deref-trait/deref-trait-and-example.md#deref)
and returns the new [`Result`](result-enum.md).

### Examples

```rust
let x: Result<String, u32> = Ok("hello".to_string());
let y: Result<&str, &u32> = Ok("hello");
assert_eq!(x.as_deref(), y);

let x: Result<String, u32> = Err(42);
let y: Result<&str, &u32> = Err(&42);
assert_eq!(x.as_deref(), y);
```

## `as_deref_mut`

```rust
pub fn as_deref_mut(&mut self) -> Result<&mut T::Target, &mut E>
where
    T: DerefMut,
```

`impl<T, E> Result<T, E>`. Stable since 1.47.0; const is nightly-only: `const_convert`.

Converts from `Result<T, E>` (or `&mut Result<T, E>`) to `Result<&mut <T as DerefMut>::Target, &mut E>`.

Coerces the [`Ok`](result-enum.md) variant of the original [`Result`](result-enum.md) via [`DerefMut`](../../ops/deref-trait/deref-mut-trait.md)
and returns the new [`Result`](result-enum.md).

### Examples

```rust
let mut s = "HELLO".to_string();
let mut x: Result<String, u32> = Ok("hello".to_string());
let y: Result<&mut str, &mut u32> = Ok(&mut s);
assert_eq!(x.as_deref_mut().map(|x| { x.make_ascii_uppercase(); x }), y);

let mut i = 42;
let mut x: Result<String, u32> = Err(42);
let y: Result<&mut str, &mut u32> = Err(&mut i);
assert_eq!(x.as_deref_mut().map(|x| { x.make_ascii_uppercase(); x }), y);
```

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs#L1045).
