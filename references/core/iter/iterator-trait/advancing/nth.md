# `Iterator`: `nth`

```rust
fn nth(&mut self, n: usize) -> Option<Self::Item>
```

Provided. Stable since 1.0.0.

Returns the `n`th element of the iterator.

Like most indexing operations, the count starts from zero, so `nth(0)`
returns the first value, `nth(1)` the second, and so on.

Note that all preceding elements, as well as the returned element, will be
consumed from the iterator. That means that the preceding elements will be
discarded, and also that calling `nth(0)` multiple times on the same iterator
will return different elements.

`nth()` will return [`None`](../../../option/option-enum/option-enum.md) if `n` is greater than or equal to the length of the
iterator.

## Examples

Basic usage:

```rust
let a = [1, 2, 3];
assert_eq!(a.into_iter().nth(1), Some(2));
```

Calling `nth()` multiple times doesn't rewind the iterator:

```rust
let a = [1, 2, 3];

let mut iter = a.into_iter();

assert_eq!(iter.nth(1), Some(2));
assert_eq!(iter.nth(1), None);
```

Returning `None` if there are less than `n + 1` elements:

```rust
let a = [1, 2, 3];
assert_eq!(a.into_iter().nth(10), None);
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L388).
