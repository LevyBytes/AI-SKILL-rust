# `Box`: moving the value out with `into_inner` and `take`

## `into_inner`

```rust
pub fn into_inner(boxed: Self) -> T
```

`impl<T, A: Allocator> Box<T, A>`. Nightly-only: `box_into_inner`.

Consumes the `Box`, returning the wrapped value.

### Examples

```rust
#![feature(box_into_inner)]

let c = Box::new(5);

assert_eq!(Box::into_inner(c), 5);
```

## `take`

```rust
pub fn take(boxed: Self) -> (T, Box<MaybeUninit<T>, A>)
```

`impl<T, A: Allocator> Box<T, A>`. Stable since 1.100.0.

Consumes the `Box` without consuming its allocation, returning the wrapped value and a `Box`
to the uninitialized memory where the wrapped value used to live.

This can be used together with [`write`](uninitialized-memory/assume-init-and-write.md#write) to reuse the allocation for multiple
boxed values.

### Examples

```rust
let c = Box::new(5);

// take the value out of the box
let (value, uninit) = Box::take(c);
assert_eq!(value, 5);

// reuse the box for a second value
let c = Box::write(uninit, 6);
assert_eq!(*c, 6);
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L675).
