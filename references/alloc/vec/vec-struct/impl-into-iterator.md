# `Vec`: iterating by value with `IntoIterator`

```rust
impl<T, A: Allocator> IntoIterator for Vec<T, A> {
    fn into_iter(self) -> Self::IntoIter;
}
```

Stable since 1.0.0.

Creates a consuming iterator, that is, one that moves each value out of
the vector (from start to end). The vector cannot be used after calling
this.

## Examples

```rust
let v = vec!["a".to_string(), "b".to_string()];
let mut v_iter = v.into_iter();

let first_element: Option<String> = v_iter.next();

assert_eq!(first_element, Some("a".to_string()));
assert_eq!(v_iter.next(), Some("b".to_string()));
assert_eq!(v_iter.next(), None);
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L3963).
