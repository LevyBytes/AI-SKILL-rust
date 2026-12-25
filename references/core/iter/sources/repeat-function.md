# `std::iter::repeat` function: endless copies of a value

```rust
pub fn repeat<T: Clone>(elt: T) -> Repeat<T>
```

`std::iter::repeat`, also `core::iter::repeat`. Stable since 1.0.0.

Creates a new iterator that endlessly repeats a single element.

The `repeat()` function repeats a single value over and over again.

Infinite iterators like `repeat()` are often used with adapters like
[`Iterator::take()`](../iterator-trait/adapting/take.md), in order to make them finite.

If you know the number of repetitions in advance, consider using [`repeat_n()`](repeat-n-function-and-struct.md#repeat_n)
instead, as it is more efficient and conveys the intent more clearly.

Use [`str::repeat()`](../../../alloc/str/repeat.md) instead of this function if you just want to repeat
a char/string `n` times.

If the element type of the iterator you need does not implement `Clone`,
or if you do not want to keep the repeated element in memory, you can
instead use the [`repeat_with()`](repeat-with-function-and-struct.md#repeat_with) function.

## Examples

Basic usage:

```rust
use std::iter;

// the number four 4ever:
let mut fours = iter::repeat(4);

assert_eq!(Some(4), fours.next());
assert_eq!(Some(4), fours.next());
assert_eq!(Some(4), fours.next());
assert_eq!(Some(4), fours.next());
assert_eq!(Some(4), fours.next());

// yup, still four
assert_eq!(Some(4), fours.next());
```

Going finite with [`Iterator::take()`](../iterator-trait/adapting/take.md):

```rust
use std::iter;

// that last example was too many fours. Let's only have four fours.
let mut four_fours = iter::repeat(4).take(4);

assert_eq!(Some(4), four_fours.next());
assert_eq!(Some(4), four_fours.next());
assert_eq!(Some(4), four_fours.next());
assert_eq!(Some(4), four_fours.next());

// ... and now we're done
assert_eq!(None, four_fours.next());
```

Source: [`repeat.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/sources/repeat.rs#L64).
