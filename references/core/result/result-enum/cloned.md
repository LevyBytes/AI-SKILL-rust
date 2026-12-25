# `Result`: `cloned` for `Result<&T, E>` and `Result<&mut T, E>`

## `cloned`

```rust
pub fn cloned(self) -> Result<T, E>
where
    T: Clone,
```

`impl<T, E> Result<&T, E>`. Stable since 1.59.0.

Maps a `Result<&T, E>` to a `Result<T, E>` by cloning the contents of the
`Ok` part.

### Examples

```rust
let val = 12;
let x: Result<&i32, i32> = Ok(&val);
assert_eq!(x, Ok(&12));
let cloned = x.cloned();
assert_eq!(cloned, Ok(12));
```

## `cloned` for `Result<&mut T, E>`

```rust
pub fn cloned(self) -> Result<T, E>
where
    T: Clone,
```

`impl<T, E> Result<&mut T, E>`. Stable since 1.59.0.

Maps a `Result<&mut T, E>` to a `Result<T, E>` by cloning the contents of the
`Ok` part.

### Examples

```rust
let mut val = 12;
let x: Result<&mut i32, i32> = Ok(&mut val);
assert_eq!(x, Ok(&mut 12));
let cloned = x.cloned();
assert_eq!(cloned, Ok(12));
```

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs#L1740).
