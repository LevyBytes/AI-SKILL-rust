# `DoubleEndedIterator`: `rfold`

```rust
fn rfold<B, F>(self, init: B, f: F) -> B
where
    Self: Sized,
    F: FnMut(B, Self::Item) -> B,
```

Provided. Stable since 1.27.0; const is nightly-only: `const_iter`.

An iterator method that reduces the iterator's elements to a single,
final value, starting from the back.

This is the reverse version of [`Iterator::fold()`](../iterator-trait/folding/fold-and-note-to-implementors.md): it takes elements
starting from the back of the iterator.

`rfold()` takes two arguments: an initial value, and a closure with two
arguments: an 'accumulator', and an element. The closure returns the value that
the accumulator should have for the next iteration.

The initial value is the value the accumulator will have on the first
call.

After applying this closure to every element of the iterator, `rfold()`
returns the accumulator.

This operation is sometimes called 'reduce' or 'inject'.

Folding is useful whenever you have a collection of something, and want
to produce a single value from it.

Note: `rfold()` combines elements in a *right-associative* fashion. For associative
operators like `+`, the order the elements are combined in is not important, but for non-associative
operators like `-` the order will affect the final result.
For a *left-associative* version of `rfold()`, see [`Iterator::fold()`](../iterator-trait/folding/fold-and-note-to-implementors.md).

## Examples

Basic usage:

```rust
let a = [1, 2, 3];

// the sum of all of the elements of a
let sum = a.iter()
           .rfold(0, |acc, &x| acc + x);

assert_eq!(sum, 6);
```

This example demonstrates the right-associative nature of `rfold()`:
it builds a string, starting with an initial value
and continuing with each element from the back until the front:

```rust
let numbers = [1, 2, 3, 4, 5];

let zero = "0".to_string();

let result = numbers.iter().rfold(zero, |acc, &x| {
    format!("({x} + {acc})")
});

assert_eq!(result, "(1 + (2 + (3 + (4 + (5 + 0)))))");
```

Source: [`double_ended.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/double_ended.rs#L353).
