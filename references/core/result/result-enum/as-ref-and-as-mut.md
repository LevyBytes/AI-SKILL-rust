# `Result`: `as_ref` and `as_mut`

## `as_ref`

```rust
pub const fn as_ref(&self) -> Result<&T, &E>
```

`impl<T, E> Result<T, E>`. Stable since 1.0.0; const since 1.48.0.

Converts from `&Result<T, E>` to `Result<&T, &E>`.

Produces a new `Result`, containing a reference
into the original, leaving the original in place.

### Examples

```rust
let x: Result<u32, &str> = Ok(2);
assert_eq!(x.as_ref(), Ok(&2));

let x: Result<u32, &str> = Err("Error");
assert_eq!(x.as_ref(), Err(&"Error"));
```

## `as_mut`

```rust
pub const fn as_mut(&mut self) -> Result<&mut T, &mut E>
```

`impl<T, E> Result<T, E>`. Stable since 1.0.0; const since 1.83.0.

Converts from `&mut Result<T, E>` to `Result<&mut T, &mut E>`.

### Examples

```rust
fn mutate(r: &mut Result<i32, i32>) {
    match r.as_mut() {
        Ok(v) => *v = 42,
        Err(e) => *e = 0,
    }
}

let mut x: Result<i32, i32> = Ok(2);
mutate(&mut x);
assert_eq!(x.unwrap(), 42);

let mut x: Result<i32, i32> = Err(13);
mutate(&mut x);
assert_eq!(x.unwrap_err(), 0);
```

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs#L769).
