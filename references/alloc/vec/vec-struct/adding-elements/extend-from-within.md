# `Vec`: `extend_from_within`

```rust
pub fn extend_from_within<R>(&mut self, src: R)
where
    R: RangeBounds<usize>,
```

`impl<T: Clone, A: Allocator> Vec<T, A>`. Stable since 1.53.0.

Given a range `src`, clones a slice of elements in that range and appends it to the end.

`src` must be a range that can form a valid subslice of the `Vec`.

## Panics

Panics if starting index is greater than the end index, if the index is
greater than the length of the vector, or if the new capacity exceeds
`isize::MAX` _bytes_.

## Examples

```rust
let mut characters = vec!['a', 'b', 'c', 'd', 'e'];
characters.extend_from_within(2..);
assert_eq!(characters, ['a', 'b', 'c', 'd', 'e', 'c', 'd', 'e']);

let mut numbers = vec![0, 1, 2, 3, 4];
numbers.extend_from_within(..2);
assert_eq!(numbers, [0, 1, 2, 3, 4, 0, 1]);

let mut strings = vec![String::from("hello"), String::from("world"), String::from("!")];
strings.extend_from_within(1..=2);
assert_eq!(strings, ["hello", "world", "!", "world", "!"]);
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L3593).
