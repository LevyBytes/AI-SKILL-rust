# `Rc`: `From` into `Rc<[u8]>`, `LocalWaker` and `RawWaker`

## `From<Rc<str>>` for `Rc<[u8]>`

```rust
impl From<Rc<str>> for Rc<[u8]> {
    fn from(rc: Rc<str>) -> Self;
}
```

Stable since 1.62.0.

Converts a reference-counted string slice into a byte slice.

### Example

```rust
# use std::rc::Rc;
let string: Rc<str> = Rc::from("eggplant");
let bytes: Rc<[u8]> = Rc::from(string);
assert_eq!("eggplant".as_bytes(), bytes.as_ref());
```

## `From<Rc<W>>` for `LocalWaker`

```rust
impl<W: LocalWake + 'static> From<Rc<W>> for LocalWaker {
    fn from(waker: Rc<W>) -> LocalWaker;
}
```

Nightly-only: `local_waker`.

Use a `Wake`-able type as a `LocalWaker`.

No heap allocations or atomic operations are used for this conversion.

## `From<Rc<W>>` for `RawWaker`

```rust
impl<W: LocalWake + 'static> From<Rc<W>> for RawWaker {
    fn from(waker: Rc<W>) -> RawWaker;
}
```

Nightly-only: `local_waker`.

Use a `Wake`-able type as a `RawWaker`.

No heap allocations or atomic operations are used for this conversion.

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L3163), [`task.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/task.rs).
