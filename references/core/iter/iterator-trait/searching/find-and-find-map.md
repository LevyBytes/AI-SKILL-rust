# `Iterator`: `find` and `find_map`

## `find`

```rust
fn find<P>(&mut self, predicate: P) -> Option<Self::Item>
where
    Self: Sized,
    P: FnMut(&Self::Item) -> bool,
```

Provided. Stable since 1.0.0.

Searches for an element of an iterator that satisfies a predicate.

`find()` takes a closure that returns `true` or `false`. It applies
this closure to each element of the iterator, and if any of them return
`true`, then `find()` returns [`Some(element)`](../../../option/option-enum/option-enum.md). If they all return
`false`, it returns [`None`](../../../option/option-enum/option-enum.md).

`find()` is short-circuiting; in other words, it will stop processing
as soon as the closure returns `true`.

Because `find()` takes a reference, and many iterators iterate over
references, this leads to a possibly confusing situation where the
argument is a double reference. You can see this effect in the
examples below, with `&&x`.

If you need the index of the element, see [`position()`](position.md).

### Examples

Basic usage:

```rust
let a = [1, 2, 3];

assert_eq!(a.into_iter().find(|&x| x == 2), Some(2));
assert_eq!(a.into_iter().find(|&x| x == 5), None);
```

Iterating over references:

```rust
let a = [1, 2, 3];

// `iter()` yields references i.e. `&i32` and `find()` takes a
// reference to each element.
assert_eq!(a.iter().find(|&&x| x == 2), Some(&2));
assert_eq!(a.iter().find(|&&x| x == 5), None);
```

Stopping at the first `true`:

```rust
let a = [1, 2, 3];

let mut iter = a.into_iter();

assert_eq!(iter.find(|&x| x == 2), Some(2));

// we can still use `iter`, as there are more elements.
assert_eq!(iter.next(), Some(3));
```

Note that `iter.find(f)` is equivalent to `iter.filter(f).next()`.

## `find_map`

```rust
fn find_map<B, F>(&mut self, f: F) -> Option<B>
where
    Self: Sized,
    F: FnMut(Self::Item) -> Option<B>,
```

Provided. Stable since 1.30.0.

Applies function to the elements of iterator and returns
the first non-none result.

`iter.find_map(f)` is equivalent to `iter.filter_map(f).next()`.

### Examples

```rust
let a = ["lol", "NaN", "2", "5"];

let first_number = a.iter().find_map(|s| s.parse().ok());

assert_eq!(first_number, Some(2));
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L2957).
