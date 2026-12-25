# `Enumerate`: overflow in its `Iterator` implementation

```rust
impl<I> Iterator for Enumerate<I> where I: Iterator {
    fn next(&mut self) -> Option<(usize, <I as Iterator>::Item)>;
}
```

Stable since 1.0.0.

## Overflow Behavior

The method does no guarding against overflows, so enumerating more than
`usize::MAX` elements either produces the wrong result or panics. If
overflow checks are enabled, a panic is guaranteed.

## Panics

Might panic if the index of the element overflows a `usize`.

Source: [`enumerate.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/enumerate.rs#L62).
