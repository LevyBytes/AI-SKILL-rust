# `Rc`: `From<String>`, `From<Box<T>>`, `From<Vec<T>>` and `From<Cow<B>>`

## `From<String>` for `Rc<str>`

```rust
impl From<String> for Rc<str> {
    fn from(v: String) -> Rc<str>;
}
```

Stable since 1.21.0.

Allocates a reference-counted string slice and copies `v` into it.

### Example

```rust
# use std::rc::Rc;
let original: String = "statue".to_owned();
let shared: Rc<str> = Rc::from(original);
assert_eq!("statue", &shared[..]);
```

## `From<Box<T, A>>` for `Rc<T, A>`

```rust
impl<T: ?Sized, A: AllocatorNightly> From<Box<T, A>> for Rc<T, A> {
    fn from(v: Box<T, A>) -> Rc<T, A>;
}
```

Stable since 1.21.0.

Move a boxed object to a new, reference counted, allocation.

### Example

```rust
# use std::rc::Rc;
let original: Box<i32> = Box::new(1);
let shared: Rc<i32> = Rc::from(original);
assert_eq!(1, *shared);
```

## `From<Vec<T, A>>` for `Rc<[T], A>`

```rust
impl<T, A: AllocatorNightly> From<Vec<T, A>> for Rc<[T], A> {
    fn from(v: Vec<T, A>) -> Rc<[T], A>;
}
```

Stable since 1.21.0.

Allocates a reference-counted slice and moves `v`'s items into it.

### Example

```rust
# use std::rc::Rc;
let unique: Vec<i32> = vec![1, 2, 3];
let shared: Rc<[i32]> = Rc::from(unique);
assert_eq!(&[1, 2, 3], &shared[..]);
```

## `From<Cow<'a, B>>` for `Rc<B>`

```rust
impl<'a, B> From<Cow<'a, B>> for Rc<B> where B: ToOwned + ?Sized, Rc<B>: From<&'a B> + From<B::Owned> {
    fn from(cow: Cow<'a, B>) -> Rc<B>;
}
```

Stable since 1.45.0.

Creates a reference-counted pointer from a clone-on-write pointer by
copying its content.

### Example

```rust
# use std::rc::Rc;
# use std::borrow::Cow;
let cow: Cow<'_, str> = Cow::Borrowed("eggplant");
let shared: Rc<str> = Rc::from(cow);
assert_eq!("eggplant", &shared[..]);
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L3068).
