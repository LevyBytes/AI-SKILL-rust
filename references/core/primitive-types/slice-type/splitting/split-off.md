# `slice`: `split_off`

```rust
#[must_use = "method does not modify the slice if the range is out of bounds"]
pub fn split_off<'a, R: OneSidedRange<usize>>(
    self: &mut &'a Self,
    range: R,
) -> Option<&'a Self>
```

`impl<T> [T]`. Stable since 1.87.0.

Removes the subslice corresponding to the given range
and returns a reference to it.

Returns `None` and does not modify the slice if the given
range is out of bounds.

Note that this method only accepts one-sided ranges such as
`2..` or `..6`, but not `2..6`.

## Examples

Splitting off the first three elements of a slice:

```rust
let mut slice: &[_] = &['a', 'b', 'c', 'd'];
let mut first_three = slice.split_off(..3).unwrap();

assert_eq!(slice, &['d']);
assert_eq!(first_three, &['a', 'b', 'c']);
```

Splitting off a slice starting with the third element:

```rust
let mut slice: &[_] = &['a', 'b', 'c', 'd'];
let mut tail = slice.split_off(2..).unwrap();

assert_eq!(slice, &['a', 'b']);
assert_eq!(tail, &['c', 'd']);
```

Getting `None` when `range` is out of bounds:

```rust
let mut slice: &[_] = &['a', 'b', 'c', 'd'];

assert_eq!(None, slice.split_off(5..));
assert_eq!(None, slice.split_off(..5));
assert_eq!(None, slice.split_off(..=4));
let expected: &[char] = &['a', 'b', 'c', 'd'];
assert_eq!(Some(expected), slice.split_off(..4));
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L4926).
