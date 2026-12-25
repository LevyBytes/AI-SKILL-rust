# `Result`: `iter`, `iter_mut` and `IntoIterator`

## `iter`

```rust
pub fn iter(&self) -> Iter<'_, T>
```

`impl<T, E> Result<T, E>`. Stable since 1.0.0; const is nightly-only: `const_result_trait_fn`.

Returns an iterator over the possibly contained value.

The iterator yields one value if the result is [`Result::Ok`](result-enum.md), otherwise none.

### Examples

```rust
let x: Result<u32, &str> = Ok(7);
assert_eq!(x.iter().next(), Some(&7));

let x: Result<u32, &str> = Err("nothing!");
assert_eq!(x.iter().next(), None);
```

## `iter_mut`

```rust
pub fn iter_mut(&mut self) -> IterMut<'_, T>
```

`impl<T, E> Result<T, E>`. Stable since 1.0.0; const is nightly-only: `const_result_trait_fn`.

Returns a mutable iterator over the possibly contained value.

The iterator yields one value if the result is [`Result::Ok`](result-enum.md), otherwise none.

### Examples

```rust
let mut x: Result<u32, &str> = Ok(7);
match x.iter_mut().next() {
    Some(v) => *v = 40,
    None => {},
}
assert_eq!(x, Ok(40));

let mut x: Result<u32, &str> = Err("nothing!");
assert_eq!(x.iter_mut().next(), None);
```

## `IntoIterator` for `Result<T, E>`

```rust
impl<T, E> IntoIterator for Result<T, E> {
    fn into_iter(self) -> IntoIter<T>;
}
```

Stable since 1.0.0.

Returns a consuming iterator over the possibly contained value.

The iterator yields one value if the result is [`Result::Ok`](result-enum.md), otherwise none.

### Examples

```rust
let x: Result<u32, &str> = Ok(5);
let v: Vec<u32> = x.into_iter().collect();
assert_eq!(v, [5]);

let x: Result<u32, &str> = Err("nothing!");
let v: Vec<u32> = x.into_iter().collect();
assert_eq!(v, []);
```

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs#L1100).
