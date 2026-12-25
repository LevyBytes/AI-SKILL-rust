# `Arc`: `From<&[T]>`, `From<&mut [T]>`, `From<&str>` and `From<&mut str>`

## `From<&[T]>` for `Arc<[T]>`

```rust
impl<T: Clone> From<&[T]> for Arc<[T]> {
    fn from(v: &[T]) -> Arc<[T]>;
}
```

Stable since 1.21.0.

Allocates a reference-counted slice and fills it by cloning `v`'s items.

### Example

```rust
# use std::sync::Arc;
let original: &[i32] = &[1, 2, 3];
let shared: Arc<[i32]> = Arc::from(original);
assert_eq!(&[1, 2, 3], &shared[..]);
```

## `From<&mut [T]>` for `Arc<[T]>`

```rust
impl<T: Clone> From<&mut [T]> for Arc<[T]> {
    fn from(v: &mut [T]) -> Arc<[T]>;
}
```

Stable since 1.84.0.

Allocates a reference-counted slice and fills it by cloning `v`'s items.

### Example

```rust
# use std::sync::Arc;
let mut original = [1, 2, 3];
let original: &mut [i32] = &mut original;
let shared: Arc<[i32]> = Arc::from(original);
assert_eq!(&[1, 2, 3], &shared[..]);
```

## `From<&str>` for `Arc<str>`

```rust
impl From<&str> for Arc<str> {
    fn from(v: &str) -> Arc<str>;
}
```

Stable since 1.21.0.

Allocates a reference-counted `str` and copies `v` into it.

### Example

```rust
# use std::sync::Arc;
let shared: Arc<str> = Arc::from("eggplant");
assert_eq!("eggplant", &shared[..]);
```

## `From<&mut str>` for `Arc<str>`

```rust
impl From<&mut str> for Arc<str> {
    fn from(v: &mut str) -> Arc<str>;
}
```

Stable since 1.84.0.

Allocates a reference-counted `str` and copies `v` into it.

### Example

```rust
# use std::sync::Arc;
let mut original = String::from("eggplant");
let original: &mut str = &mut original;
let shared: Arc<str> = Arc::from(original);
assert_eq!("eggplant", &shared[..]);
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L4082).
