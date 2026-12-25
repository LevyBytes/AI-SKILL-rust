# `Iterator`: `scan`

```rust
fn scan<St, B, F>(self, initial_state: St, f: F) -> Scan<Self, St, F>
where
    Self: Sized,
    F: FnMut(&mut St, Self::Item) -> Option<B>,
```

Provided. Stable since 1.0.0; const is nightly-only: `const_iter`.

An iterator adapter which, like [`fold`](../folding/fold-and-note-to-implementors.md), holds internal state, but
unlike [`fold`](../folding/fold-and-note-to-implementors.md), produces a new iterator.

`scan()` takes two arguments: an initial value which seeds the internal
state, and a closure with two arguments, the first being a mutable
reference to the internal state and the second an iterator element.
The closure can assign to the internal state to share state between
iterations.

On iteration, the closure will be applied to each element of the
iterator and the return value from the closure, an [`Option`](../../../option/option-enum/option-enum.md), is
returned by the `next` method. Thus the closure can return
`Some(value)` to yield `value`, or `None` to end the iteration.

## Examples

```rust
let a = [1, 2, 3, 4];

let mut iter = a.into_iter().scan(1, |state, x| {
    // each iteration, we'll multiply the state by the element ...
    *state = *state * x;

    // ... and terminate if the state exceeds 6
    if *state > 6 {
        return None;
    }
    // ... else yield the negation of the state
    Some(-*state)
});

assert_eq!(iter.next(), Some(-1));
assert_eq!(iter.next(), Some(-2));
assert_eq!(iter.next(), Some(-6));
assert_eq!(iter.next(), None);
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L1494).
