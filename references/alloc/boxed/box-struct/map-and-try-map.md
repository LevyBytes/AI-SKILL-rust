# `Box`: transforming the value with `map` and `try_map`

## `map`

```rust
pub fn map<U>(this: Self, f: impl FnOnce(T) -> U) -> Box<U, A>
```

`impl<T, A: Allocator> Box<T, A>`. Stable since 1.100.0.

Maps the value in a box, reusing the allocation if possible.

`f` is called on the value in the box, and the result is returned, also boxed.

Note: this is an associated function, which means that you have
to call it as `Box::map(b, f)` instead of `b.map(f)`. This
is so that there is no conflict with a method on the inner type.

### Examples

```rust
let b = Box::new(7);
let new = Box::map(b, |i| i + 7);
assert_eq!(*new, 14);
```

## `try_map`

```rust
pub fn try_map<R>(
    this: Self,
    f: impl FnOnce(T) -> R,
) -> <R::Residual as Residual<Box<R::Output, A>>>::TryType
where
    R: Try,
    R::Residual: Residual<Box<R::Output, A>>,
```

`impl<T, A: Allocator> Box<T, A>`. Nightly-only: `smart_pointer_try_map`.

Attempts to map the value in a box, reusing the allocation if possible.

`f` is called on the value in the box, and if the operation succeeds, the result is
returned, also boxed.

Note: this is an associated function, which means that you have
to call it as `Box::try_map(b, f)` instead of `b.try_map(f)`. This
is so that there is no conflict with a method on the inner type.

### Examples

```rust
#![feature(smart_pointer_try_map)]

let b = Box::new(7);
let new = Box::try_map(b, u32::try_from).unwrap();
assert_eq!(*new, 7);
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L727).
