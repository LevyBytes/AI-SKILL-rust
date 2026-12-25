# `Iterator::zip`: infinite iterators, `enumerate` and readable alternatives

## Examples

Basic usage:

```rust
let s1 = "abc".chars();
let s2 = "def".chars();

let mut iter = s1.zip(s2);

assert_eq!(iter.next(), Some(('a', 'd')));
assert_eq!(iter.next(), Some(('b', 'e')));
assert_eq!(iter.next(), Some(('c', 'f')));
assert_eq!(iter.next(), None);
```

Since the argument to `zip()` uses [`IntoIterator`](../../into-iterator-trait.md), we can pass
anything that can be converted into an [`Iterator`](../iterator-trait-and-item.md), not just an
[`Iterator`](../iterator-trait-and-item.md) itself. For example, arrays (`[T]`) implement
[`IntoIterator`](../../into-iterator-trait.md), and so can be passed to `zip()` directly:

```rust
let a1 = [1, 2, 3];
let a2 = [4, 5, 6];

let mut iter = a1.into_iter().zip(a2);

assert_eq!(iter.next(), Some((1, 4)));
assert_eq!(iter.next(), Some((2, 5)));
assert_eq!(iter.next(), Some((3, 6)));
assert_eq!(iter.next(), None);
```

`zip()` is often used to zip an infinite iterator to a finite one.
This works because the finite iterator will eventually return [`None`](../../../option/option-enum/option-enum.md),
ending the zipper. Zipping with `(0..)` can look a lot like [`enumerate`](enumerate.md):

```rust
let enumerate: Vec<_> = "foo".chars().enumerate().collect();

let zipper: Vec<_> = (0..).zip("foo".chars()).collect();

assert_eq!((0, 'f'), enumerate[0]);
assert_eq!((0, 'f'), zipper[0]);

assert_eq!((1, 'o'), enumerate[1]);
assert_eq!((1, 'o'), zipper[1]);

assert_eq!((2, 'o'), enumerate[2]);
assert_eq!((2, 'o'), zipper[2]);
```

If both iterators have roughly equivalent syntax, it may be more readable to use [`zip`](../../adapter-types/zip-function-and-zip-struct.md#zip):

```rust
use std::iter::zip;

let a = [1, 2, 3];
let b = [2, 3, 4];

let mut zipped = zip(
    a.into_iter().map(|x| x * 2).skip(1),
    b.into_iter().map(|x| x * 2).skip(1),
);

assert_eq!(zipped.next(), Some((4, 6)));
assert_eq!(zipped.next(), Some((6, 8)));
assert_eq!(zipped.next(), None);
```

compared to:

```rust
# let a = [1, 2, 3];
# let b = [2, 3, 4];
#
let mut zipped = a
    .into_iter()
    .map(|x| x * 2)
    .skip(1)
    .zip(b.into_iter().map(|x| x * 2).skip(1));
#
# assert_eq!(zipped.next(), Some((4, 6)));
# assert_eq!(zipped.next(), Some((6, 8)));
# assert_eq!(zipped.next(), None);
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L629).
