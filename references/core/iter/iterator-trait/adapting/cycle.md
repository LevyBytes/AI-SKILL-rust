# `Iterator`: `cycle`

```rust
fn cycle(self) -> Cycle<Self>
where
    Self: Sized + Clone,
```

Provided. Stable since 1.0.0; const is nightly-only: `const_iter`.

Repeats an iterator endlessly.

Instead of stopping at [`None`](../../../option/option-enum/option-enum.md), the iterator will instead start again,
from the beginning. After iterating again, it will start at the
beginning again. And again. And again. Forever. Note that in case the
original iterator is empty, the resulting iterator will also be empty.

## Examples

```rust
let a = [1, 2, 3];

let mut iter = a.into_iter().cycle();

loop {
    assert_eq!(iter.next(), Some(1));
    assert_eq!(iter.next(), Some(2));
    assert_eq!(iter.next(), Some(3));
#   break;
}
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L3596).
