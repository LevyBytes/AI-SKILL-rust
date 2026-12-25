# `Vec`: counting elements with `len` and `is_empty`

## `len`

```rust
pub const fn len(&self) -> usize
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.0.0; const since 1.87.0.

Returns the number of elements in the vector, also referred to
as its 'length'.

### Examples

```rust
let a = vec![1, 2, 3];
assert_eq!(a.len(), 3);
```

## `is_empty`

```rust
pub const fn is_empty(&self) -> bool
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.0.0; const since 1.87.0.

Returns `true` if the vector contains no elements.

### Examples

```rust
let mut v = Vec::new();
assert!(v.is_empty());

v.push(1);
assert!(!v.is_empty());
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L3054).
