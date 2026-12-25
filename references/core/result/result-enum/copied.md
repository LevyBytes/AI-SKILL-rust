# `Result`: `copied` for `Result<&T, E>` and `Result<&mut T, E>`

## `copied`

```rust
pub const fn copied(self) -> Result<T, E>
where
    T: Copy,
```

`impl<T, E> Result<&T, E>`. Stable since 1.59.0; const since 1.83.0.

Maps a `Result<&T, E>` to a `Result<T, E>` by copying the contents of the
`Ok` part.

### Examples

```rust
let val = 12;
let x: Result<&i32, i32> = Ok(&val);
assert_eq!(x, Ok(&12));
let copied = x.copied();
assert_eq!(copied, Ok(12));
```

## `copied` for `Result<&mut T, E>`

```rust
pub const fn copied(self) -> Result<T, E>
where
    T: Copy,
```

`impl<T, E> Result<&mut T, E>`. Stable since 1.59.0; const since 1.83.0.

Maps a `Result<&mut T, E>` to a `Result<T, E>` by copying the contents of the
`Ok` part.

### Examples

```rust
let mut val = 12;
let x: Result<&mut i32, i32> = Ok(&mut val);
assert_eq!(x, Ok(&mut 12));
let copied = x.copied();
assert_eq!(copied, Ok(12));
```

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs#L1713).
