# `Option`: `iter`, `iter_mut` and `IntoIterator`

## `iter`

```rust
pub fn iter(&self) -> Iter<'_, T>
```

`impl<T> Option<T>`. Stable since 1.0.0.

Returns an iterator over the possibly contained value.

### Examples

```rust
let x = Some(4);
assert_eq!(x.iter().next(), Some(&4));

let x: Option<u32> = None;
assert_eq!(x.iter().next(), None);
```

## `iter_mut`

```rust
pub fn iter_mut(&mut self) -> IterMut<'_, T>
```

`impl<T> Option<T>`. Stable since 1.0.0.

Returns a mutable iterator over the possibly contained value.

### Examples

```rust
let mut x = Some(4);
match x.iter_mut().next() {
    Some(v) => *v = 42,
    None => {},
}
assert_eq!(x, Some(42));

let mut x: Option<u32> = None;
assert_eq!(x.iter_mut().next(), None);
```

## `IntoIterator` for `Option<T>`

```rust
impl<T> IntoIterator for Option<T> {
    fn into_iter(self) -> IntoIter<T>;
}
```

Stable since 1.0.0; const is nightly-only: `const_iter`.

Returns a consuming iterator over the possibly contained value.

### Examples

```rust
let x = Some("string");
let v: Vec<&str> = x.into_iter().collect();
assert_eq!(v, ["string"]);

let x = None;
let v: Vec<&str> = x.into_iter().collect();
assert!(v.is_empty());
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L1436).
