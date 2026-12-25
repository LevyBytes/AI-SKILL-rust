# `Iterator`: `map_windows`

```rust
fn map_windows<F, R, const N: usize>(self, f: F) -> MapWindows<Self, F, N>
where
    Self: Sized,
    F: FnMut(&[Self::Item; N]) -> R,
```

Provided. Nightly-only: `iter_map_windows`; const is nightly-only: `const_iter`.

Calls the given function `f` for each contiguous window of size `N` over
`self` and returns an iterator over the outputs of `f`. Like [`slice::windows()`](../../../primitive-types/slice-type/chunks-and-windows/windows-and-array-windows.md#windows),
the windows during mapping overlap as well.

In the following example, the closure is called three times with the
arguments `&['a', 'b']`, `&['b', 'c']` and `&['c', 'd']` respectively.

```rust
#![feature(iter_map_windows)]

let strings = "abcd".chars()
    .map_windows(|[x, y]| format!("{}+{}", x, y))
    .collect::<Vec<String>>();

assert_eq!(strings, vec!["a+b", "b+c", "c+d"]);
```

Note that the const parameter `N` is usually inferred by the
destructured argument in the closure.

The returned iterator yields 𝑘 − `N` + 1 items (where 𝑘 is the number of
items yielded by `self`). If 𝑘 is less than `N`, this method yields an
empty iterator.

## Panics

Panics if `N` is zero.

## Examples

Building the sums of neighboring numbers.

```rust
#![feature(iter_map_windows)]

let mut it = [1, 3, 8, 1].iter().map_windows(|&[a, b]| a + b);
assert_eq!(it.next(), Some(4));  // 1 + 3
assert_eq!(it.next(), Some(11)); // 3 + 8
assert_eq!(it.next(), Some(9));  // 8 + 1
assert_eq!(it.next(), None);
```

Since the elements in the following example implement `Copy`, we can
just copy the array and get an iterator over the windows.

```rust
#![feature(iter_map_windows)]

let mut it = "ferris".chars().map_windows(|w: &[_; 3]| *w);
assert_eq!(it.next(), Some(['f', 'e', 'r']));
assert_eq!(it.next(), Some(['e', 'r', 'r']));
assert_eq!(it.next(), Some(['r', 'r', 'i']));
assert_eq!(it.next(), Some(['r', 'i', 's']));
assert_eq!(it.next(), None);
```

You can also use this function to check the sortedness of an iterator.
For the simple case, rather use [`Iterator::is_sorted`](../comparing/is-sorted-is-sorted-by-and-by-key.md#is_sorted).

```rust
#![feature(iter_map_windows)]

let mut it = [0.5, 1.0, 3.5, 3.0, 8.5, 8.5, f32::NAN].iter()
    .map_windows(|[a, b]| a <= b);

assert_eq!(it.next(), Some(true));  // 0.5 <= 1.0
assert_eq!(it.next(), Some(true));  // 1.0 <= 3.5
assert_eq!(it.next(), Some(false)); // 3.5 <= 3.0
assert_eq!(it.next(), Some(true));  // 3.0 <= 8.5
assert_eq!(it.next(), Some(true));  // 8.5 <= 8.5
assert_eq!(it.next(), Some(false)); // 8.5 <= NAN
assert_eq!(it.next(), None);
```

For non-fused iterators, the window is reset after `None` is yielded.

The full example is in [map-windows-example.rs](../../../../../assets/core/map-windows-example.rs), 56 lines.

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L1764).
