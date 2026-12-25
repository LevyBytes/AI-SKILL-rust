# `DoubleEndedIterator`: `rfind`

```rust
fn rfind<P>(&mut self, predicate: P) -> Option<Self::Item>
where
    Self: Sized,
    P: FnMut(&Self::Item) -> bool,
```

Provided. Stable since 1.27.0; const is nightly-only: `const_iter`.

Searches for an element of an iterator from the back that satisfies a predicate.

`rfind()` takes a closure that returns `true` or `false`. It applies
this closure to each element of the iterator, starting at the end, and if any
of them return `true`, then `rfind()` returns [`Some(element)`](../../option/option-enum/option-enum.md). If they all return
`false`, it returns [`None`](../../option/option-enum/option-enum.md).

`rfind()` is short-circuiting; in other words, it will stop processing
as soon as the closure returns `true`.

Because `rfind()` takes a reference, and many iterators iterate over
references, this leads to a possibly confusing situation where the
argument is a double reference. You can see this effect in the
examples below, with `&&x`.

## Examples

Basic usage:

```rust
let a = [1, 2, 3];

assert_eq!(a.into_iter().rfind(|&x| x == 2), Some(2));
assert_eq!(a.into_iter().rfind(|&x| x == 5), None);
```

Iterating over references:

```rust
let a = [1, 2, 3];

// `iter()` yields references i.e. `&i32` and `rfind()` takes a
// reference to each element.
assert_eq!(a.iter().rfind(|&&x| x == 2), Some(&2));
assert_eq!(a.iter().rfind(|&&x| x == 5), None);
```

Stopping at the first `true`:

```rust
let a = [1, 2, 3];

let mut iter = a.iter();

assert_eq!(iter.rfind(|&&x| x == 2), Some(&2));

// we can still use `iter`, as there are more elements.
assert_eq!(iter.next_back(), Some(&1));
```

Source: [`double_ended.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/double_ended.rs#L418).
