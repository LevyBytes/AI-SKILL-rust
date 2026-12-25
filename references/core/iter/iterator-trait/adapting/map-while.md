# `Iterator`: `map_while`

```rust
fn map_while<B, P>(self, predicate: P) -> MapWhile<Self, P>
where
    Self: Sized,
    P: FnMut(Self::Item) -> Option<B>,
```

Provided. Stable since 1.57.0; const is nightly-only: `const_iter`.

Creates an iterator that both yields elements based on a predicate and maps.

`map_while()` takes a closure as an argument. It will call this
closure on each element of the iterator, and yield elements
while it returns [`Some(_)`](../../../option/option-enum/option-enum.md).

## Examples

Basic usage:

```rust
let a = [-1i32, 4, 0, 1];

let mut iter = a.into_iter().map_while(|x| 16i32.checked_div(x));

assert_eq!(iter.next(), Some(-16));
assert_eq!(iter.next(), Some(4));
assert_eq!(iter.next(), None);
```

Here's the same example, but with [`take_while`](take-while.md) and [`map`](map.md):

```rust
let a = [-1i32, 4, 0, 1];

let mut iter = a.into_iter()
                .map(|x| 16i32.checked_div(x))
                .take_while(|x| x.is_some())
                .map(|x| x.unwrap());

assert_eq!(iter.next(), Some(-16));
assert_eq!(iter.next(), Some(4));
assert_eq!(iter.next(), None);
```

Stopping after an initial [`None`](../../../option/option-enum/option-enum.md):

```rust
let a = [0, 1, 2, -3, 4, 5, -6];

let iter = a.into_iter().map_while(|x| u32::try_from(x).ok());
let vec: Vec<_> = iter.collect();

// We have more elements that could fit in u32 (such as 4, 5), but `map_while` returned `None` for `-3`
// (as the `predicate` returned `None`) and `collect` stops at the first `None` encountered.
assert_eq!(vec, [0, 1, 2]);
```

Because `map_while()` needs to look at the value in order to see if it
should be included or not, consuming iterators will see that it is
removed:

```rust
let a = [1, 2, -3, 4];
let mut iter = a.into_iter();

let result: Vec<u32> = iter.by_ref()
                           .map_while(|n| u32::try_from(n).ok())
                           .collect();

assert_eq!(result, [1, 2]);

let result: Vec<i32> = iter.collect();

assert_eq!(result, [4]);
```

The `-3` is no longer there, because it was consumed in order to see if
the iteration should stop, but wasn't placed back into the iterator.

Note that unlike [`take_while`](take-while.md) this iterator is **not** fused.
It is also not specified what this iterator returns after the first [`None`](../../../option/option-enum/option-enum.md) is returned.
If you need a fused iterator, use [`fuse`](fuse.md).

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L1346).
