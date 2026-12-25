# `Rc`: pinned pointers with `pin` and `pin_in`

## `pin`

```rust
#[must_use]
pub fn pin(value: T) -> Pin<Rc<T>>
```

`impl<T> Rc<T>`. Stable since 1.33.0.

Constructs a new `Pin<Rc<T>>`. If `T` does not implement `Unpin`, then
`value` will be pinned in memory and unable to be moved.

## `pin_in`

```rust
pub fn pin_in(value: T, alloc: A) -> Pin<Self>
where
    A: 'static,
```

`impl<T, A: Allocator> Rc<T, A>`. Nightly-only: `allocator_ext`.

Constructs a new `Pin<Rc<T>>` in the provided allocator. If `T` does not implement `Unpin`, then
`value` will be pinned in memory and unable to be moved.

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L658).
