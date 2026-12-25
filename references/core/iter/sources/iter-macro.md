# `std::iter::iter!` macro: closures that yield

```rust
pub macro iter($($t:tt)*) {
    ...
}
```

`std::iter::iter`, also `core::iter::iter`. Nightly-only: `iter_macro`.

Creates a new closure that returns an iterator where each iteration steps the given
generator to the next `yield` statement.

Similar to [`iter::from_fn`](from-fn-function-and-struct.md#from_fn), but allows arbitrary control flow.

## Examples

```rust
#![feature(iter_macro, coroutines)]

let it = std::iter::iter!{|| {
    yield 1;
    yield 2;
    yield 3;
} }();
let v: Vec<_> = it.collect();
assert_eq!(v, [1, 2, 3]);
```

Source: [`generator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/sources/generator.rs#L24).
