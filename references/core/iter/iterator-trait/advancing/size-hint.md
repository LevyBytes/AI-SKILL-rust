# `Iterator`: `size_hint`

```rust
fn size_hint(&self) -> (usize, Option<usize>)
```

Provided. Stable since 1.0.0; const is nightly-only: `const_iter`.

Returns the bounds on the remaining length of the iterator.

Specifically, `size_hint()` returns a tuple where the first element
is the lower bound, and the second element is the upper bound.

The second half of the tuple that is returned is an [`Option<usize>`](../../../option/option-enum/option-enum.md).
A [`None`](../../../option/option-enum/option-enum.md) here means that either there is no known upper bound, or the
upper bound is larger than [`usize`](../../../primitive-types/integer-types/unsigned-types.md).

## Implementation notes

It is not enforced that an iterator implementation yields the declared
number of elements. A buggy iterator may yield less than the lower bound
or more than the upper bound of elements.

`size_hint()` is primarily intended to be used for optimizations such as
reserving space for the elements of the iterator, but must not be
trusted to e.g., omit bounds checks in unsafe code. An incorrect
implementation of `size_hint()` should not lead to memory safety
violations.

That said, the implementation should provide a correct estimation,
because otherwise it would be a violation of the trait's protocol.

The default implementation returns [`(0, None)`](../../../option/option-enum/option-enum.md) which is correct for any
iterator.

## Examples

Basic usage:

```rust
let a = [1, 2, 3];
let mut iter = a.iter();

assert_eq!((3, Some(3)), iter.size_hint());
let _ = iter.next();
assert_eq!((2, Some(2)), iter.size_hint());
```

A more complex example:

```rust
// The even numbers in the range of zero to nine.
let iter = (0..10).filter(|x| x % 2 == 0);

// We might iterate from zero to ten times. Knowing that it's five
// exactly wouldn't be possible without executing filter().
assert_eq!((0, Some(10)), iter.size_hint());

// Let's add five more numbers with chain()
let iter = (0..10).filter(|x| x % 2 == 0).chain(15..20);

// now both bounds are increased by five
assert_eq!((5, Some(15)), iter.size_hint());
```

Returning `None` for an upper bound:

```rust
// an infinite iterator has no upper bound
// and the maximum possible lower bound
let iter = 0..;

assert_eq!((usize::MAX, None), iter.size_hint());
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L189).
