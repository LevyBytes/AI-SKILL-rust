# `Arc`: `From<String>`, `From<Box<T>>`, `From<Vec<T>>` and `From<Cow<B>>`

## `From<String>` for `Arc<str>`

```rust
impl From<String> for Arc<str> {
    fn from(v: String) -> Arc<str>;
}
```

Stable since 1.21.0.

Allocates a reference-counted `str` and copies `v` into it.

### Example

```rust
# use std::sync::Arc;
let unique: String = "eggplant".to_owned();
let shared: Arc<str> = Arc::from(unique);
assert_eq!("eggplant", &shared[..]);
```

## `From<Box<T, A>>` for `Arc<T, A>`

```rust
impl<T: ?Sized, A: AllocatorNightly> From<Box<T, A>> for Arc<T, A> {
    fn from(v: Box<T, A>) -> Arc<T, A>;
}
```

Stable since 1.21.0.

Move a boxed object to a new, reference-counted allocation.

### Example

```rust
# use std::sync::Arc;
let unique: Box<str> = Box::from("eggplant");
let shared: Arc<str> = Arc::from(unique);
assert_eq!("eggplant", &shared[..]);
```

## `From<Vec<T, A>>` for `Arc<[T], A>`

```rust
impl<T, A: AllocatorNightly> From<Vec<T, A>> for Arc<[T], A> {
    fn from(v: Vec<T, A>) -> Arc<[T], A>;
}
```

Stable since 1.21.0.

Allocates a reference-counted slice and moves `v`'s items into it.

### Example

```rust
# use std::sync::Arc;
let unique: Vec<i32> = vec![1, 2, 3];
let shared: Arc<[i32]> = Arc::from(unique);
assert_eq!(&[1, 2, 3], &shared[..]);
```

## `From<Cow<'a, B>>` for `Arc<B>`

```rust
impl<'a, B> From<Cow<'a, B>> for Arc<B> where B: ToOwned + ?Sized, Arc<B>: From<&'a B> + From<B::Owned> {
    fn from(cow: Cow<'a, B>) -> Arc<B>;
}
```

Stable since 1.45.0.

Creates an atomically reference-counted pointer from a clone-on-write
pointer by copying its content.

### Example

```rust
# use std::sync::Arc;
# use std::borrow::Cow;
let cow: Cow<'_, str> = Cow::Borrowed("eggplant");
let shared: Arc<str> = Arc::from(cow);
assert_eq!("eggplant", &shared[..]);
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L4161).
