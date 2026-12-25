# `Iterator`: `advance_by`

```rust
fn advance_by(&mut self, n: usize) -> Result<(), NonZero<usize>>
```

Provided. Nightly-only: `iter_advance_by`.

Advances the iterator by `n` elements.

This method will eagerly skip `n` elements by calling [`next`](next.md) up to `n`
times until [`None`](../../../option/option-enum/option-enum.md) is encountered.

`advance_by(n)` will return `Ok(())` if the iterator successfully advances by
`n` elements, or a `Err(NonZero<usize>)` with value `k` if [`None`](../../../option/option-enum/option-enum.md) is encountered,
where `k` is remaining number of steps that could not be advanced because the iterator ran out.
If `self` is empty and `n` is non-zero, then this returns `Err(n)`.
Otherwise, `k` is always less than `n`.

Calling `advance_by(0)` can do meaningful work, for example [`Flatten`](../../adapter-types/flatten-struct.md)
can advance its outer iterator until it finds an inner iterator that is not empty, which
then often allows it to return a more accurate `size_hint()` than in its initial state.

## Examples

```rust
#![feature(iter_advance_by)]

use std::num::NonZero;

let a = [1, 2, 3, 4];
let mut iter = a.into_iter();

assert_eq!(iter.advance_by(2), Ok(()));
assert_eq!(iter.next(), Some(3));
assert_eq!(iter.advance_by(0), Ok(()));
assert_eq!(iter.advance_by(100), Err(NonZero::new(99).unwrap())); // only `4` was skipped
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L310).
