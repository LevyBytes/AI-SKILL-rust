# `Vec`: reserving capacity with `reserve` and `reserve_exact`

## `reserve`

```rust
pub fn reserve(&mut self, additional: usize)
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.0.0.

Reserves capacity for at least `additional` more elements to be inserted
in the given `Vec<T>`. The collection may reserve more space to
speculatively avoid frequent reallocations. After calling `reserve`,
capacity will be greater than or equal to `self.len() + additional`.
Does nothing if capacity is already sufficient.

### Panics

Panics if the new capacity exceeds `isize::MAX` _bytes_.

### Examples

```rust
let mut vec = vec![1];
vec.reserve(10);
assert!(vec.capacity() >= 11);
```

## `reserve_exact`

```rust
pub fn reserve_exact(&mut self, additional: usize)
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.0.0.

Reserves the minimum capacity for at least `additional` more elements to
be inserted in the given `Vec<T>`. Unlike [`reserve`](#reserve), this will not
deliberately over-allocate to speculatively avoid frequent allocations.
After calling `reserve_exact`, capacity will be greater than or equal to
`self.len() + additional`. Does nothing if the capacity is already
sufficient.

Note that the allocator may give the collection more space than it
requests. Therefore, capacity can not be relied upon to be precisely
minimal. Prefer [`reserve`](#reserve) if future insertions are expected.

### Panics

Panics if the new capacity exceeds `isize::MAX` _bytes_.

### Examples

```rust
let mut vec = vec![1];
vec.reserve_exact(10);
assert!(vec.capacity() >= 11);
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L1380).
