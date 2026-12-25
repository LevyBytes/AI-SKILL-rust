# `Rc`: default values with `Default`

## `Default` for `Rc<CStr>`

```rust
impl Default for Rc<CStr> {
    fn default() -> Self;
}
```

Stable since 1.80.0.

Creates an empty CStr inside an Rc

This may or may not share an allocation with other Rcs on the same thread.

## `Default` for `Rc<T>`

```rust
impl<T: Default> Default for Rc<T> {
    fn default() -> Self;
}
```

Stable since 1.0.0.

Creates a new `Rc<T>`, with the `Default` value for `T`.

### Examples

```rust
use std::rc::Rc;

let x: Rc<i32> = Default::default();
assert_eq!(*x, 0);
```

## `Default` for `Rc<str>`

```rust
impl Default for Rc<str> {
    fn default() -> Self;
}
```

Stable since 1.80.0.

Creates an empty `str` inside an `Rc`.

This may or may not share an allocation with other Rcs on the same thread.

## `Default` for `Rc<[T]>`

```rust
impl<T> Default for Rc<[T]> {
    fn default() -> Self;
}
```

Stable since 1.80.0.

Creates an empty `[T]` inside an `Rc`.

This may or may not share an allocation with other Rcs on the same thread.

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs#L983), [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs).
