# `Box`: copying with `Clone` and `clone_from`

## `Clone` for `Box<T, A>`

```rust
impl<T: Clone, A: Allocator + Clone> Clone for Box<T, A> {
    fn clone(&self) -> Self;
    fn clone_from(&mut self, source: &Self);
}
```

Stable since 1.0.0.

### `clone`

Returns a new box with a `clone()` of this box's contents.

#### Examples

```rust
let x = Box::new(5);
let y = x.clone();

// The value is the same
assert_eq!(x, y);

// But they are unique objects
assert_ne!(&*x as *const i32, &*y as *const i32);
```

### `clone_from`

Copies `source`'s contents into `self` without creating a new allocation.

#### Examples

```rust
let x = Box::new(5);
let mut y = Box::new(10);
let yp: *const i32 = &*y;

y.clone_from(&x);

// The value is the same
assert_eq!(x, y);

// And no allocation occurred
assert_eq!(yp, &*y);
```

## `Clone` for `Box<[T], A>`

```rust
impl<T: Clone, A: Allocator + Clone> Clone for Box<[T], A> {
    fn clone_from(&mut self, source: &Self);
}
```

Stable since 1.3.0.

Copies `source`'s contents into `self` without creating a new allocation,
so long as the two are of the same length.

### Examples

```rust
let x = Box::new([5, 6, 7]);
let mut y = Box::new([8, 9, 10]);
let yp: *const [i32] = &*y;

y.clone_from(&x);

// The value is the same
assert_eq!(x, y);

// And no allocation occurred
assert_eq!(yp, &*y);
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L2144).
