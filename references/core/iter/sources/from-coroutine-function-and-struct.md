# `std::iter::from_coroutine` and `FromCoroutine`

## `from_coroutine`

```rust
pub fn from_coroutine<G: Coroutine<Return = ()> + Unpin>(coroutine: G) -> FromCoroutine<G>
```

`std::iter::from_coroutine`, also `core::iter::from_coroutine`. Nightly-only: `iter_from_coroutine`.

Creates a new iterator where each iteration calls the provided coroutine.

Similar to [`iter::from_fn`](from-fn-function-and-struct.md#from_fn).

### Examples

```rust
#![feature(coroutines)]
#![feature(iter_from_coroutine)]

let it = std::iter::from_coroutine(#[coroutine] || {
    yield 1;
    yield 2;
    yield 3;
});
let v: Vec<_> = it.collect();
assert_eq!(v, [1, 2, 3]);
```

## `FromCoroutine` struct

```rust
pub struct FromCoroutine<G>(/* private fields */);
```

`std::iter::FromCoroutine`, also `core::iter::FromCoroutine`. Nightly-only: `iter_from_coroutine`.

An iterator over the values yielded by an underlying coroutine.

This `struct` is created by the [`iter::from_coroutine()`](#from_coroutine) function. See its documentation for
more.

### Trait implementations

```rust
impl<G: Clone> Clone for FromCoroutine<G>
impl<G: Coroutine<Return = ()> + Unpin> Iterator for FromCoroutine<G>
impl<G> Debug for FromCoroutine<G>
```

Source: [`from_coroutine.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/sources/from_coroutine.rs#L27).
