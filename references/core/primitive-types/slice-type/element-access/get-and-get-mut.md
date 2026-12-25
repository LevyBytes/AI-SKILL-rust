# `slice`: `get` and `get_mut`

## `get`

```rust
#[must_use]
pub fn get<I>(&self, index: I) -> Option<&I::Output>
where
    I: SliceIndex<Self>,
```

`impl<T> [T]`. Stable since 1.0.0; const is nightly-only: `const_index`.

Returns a reference to an element or subslice depending on the type of
index.

- If given a position, returns a reference to the element at that
  position or `None` if out of bounds.
- If given a range, returns the subslice corresponding to that range,
  or `None` if out of bounds.

### Examples

```rust
let v = [10, 40, 30];
assert_eq!(Some(&40), v.get(1));
assert_eq!(Some(&[10, 40][..]), v.get(0..2));
assert_eq!(None, v.get(3));
assert_eq!(None, v.get(0..4));
```

## `get_mut`

```rust
#[must_use]
pub fn get_mut<I>(&mut self, index: I) -> Option<&mut I::Output>
where
    I: SliceIndex<Self>,
```

`impl<T> [T]`. Stable since 1.0.0; const is nightly-only: `const_index`.

Returns a mutable reference to an element or subslice depending on the
type of index (see [`get`](#get)) or `None` if the index is out of bounds.

### Examples

```rust
let x = &mut [0, 1, 2];

if let Some(elem) = x.get_mut(1) {
    *elem = 42;
}
assert_eq!(x, &[0, 42, 2]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L574).
