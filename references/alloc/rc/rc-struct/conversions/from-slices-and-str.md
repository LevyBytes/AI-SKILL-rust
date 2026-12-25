# `Rc`: `From<&[T]>`, `From<&mut [T]>`, `From<&str>` and `From<&mut str>`

## `From<&[T]>` for `Rc<[T]>`

```rust
impl<T: Clone> From<&[T]> for Rc<[T]> {
    fn from(v: &[T]) -> Rc<[T]>;
}
```

Stable since 1.21.0.

Allocates a reference-counted slice and fills it by cloning `v`'s items.

### Example

```rust
# use std::rc::Rc;
let original: &[i32] = &[1, 2, 3];
let shared: Rc<[i32]> = Rc::from(original);
assert_eq!(&[1, 2, 3], &shared[..]);
```

## `From<&mut [T]>` for `Rc<[T]>`

```rust
impl<T: Clone> From<&mut [T]> for Rc<[T]> {
    fn from(v: &mut [T]) -> Rc<[T]>;
}
```

Stable since 1.84.0.

Allocates a reference-counted slice and fills it by cloning `v`'s items.

### Example

```rust
# use std::rc::Rc;
let mut original = [1, 2, 3];
let original: &mut [i32] = &mut original;
let shared: Rc<[i32]> = Rc::from(original);
assert_eq!(&[1, 2, 3], &shared[..]);
```

## `From<&str>` for `Rc<str>`

```rust
impl From<&str> for Rc<str> {
    fn from(v: &str) -> Rc<str>;
}
```

Stable since 1.21.0.

Allocates a reference-counted string slice and copies `v` into it.

### Example

```rust
# use std::rc::Rc;
let shared: Rc<str> = Rc::from("statue");
assert_eq!("statue", &shared[..]);
```

## `From<&mut str>` for `Rc<str>`

```rust
impl From<&mut str> for Rc<str> {
    fn from(v: &mut str) -> Rc<str>;
}
```

Stable since 1.84.0.

Allocates a reference-counted string slice and copies `v` into it.

### Example

```rust
# use std::rc::Rc;
let mut original = String::from("statue");
let original: &mut str = &mut original;
let shared: Rc<str> = Rc::from(original);
assert_eq!("statue", &shared[..]);
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L2989).
