# `Iterator`: `skip` and `skip_while`

## `skip`

```rust
fn skip(self, n: usize) -> Skip<Self>
where
    Self: Sized,
```

Provided. Stable since 1.0.0; const is nightly-only: `const_iter`.

Creates an iterator that skips the first `n` elements.

`skip(n)` skips elements until `n` elements are skipped or the end of the
iterator is reached (whichever happens first). After that, all the remaining
elements are yielded. In particular, if the original iterator is too short,
then the returned iterator is empty.

Rather than overriding this method directly, instead override the `nth` method.

### Examples

```rust
let a = [1, 2, 3];

let mut iter = a.into_iter().skip(2);

assert_eq!(iter.next(), Some(3));
assert_eq!(iter.next(), None);
```

## `skip_while`

```rust
fn skip_while<P>(self, predicate: P) -> SkipWhile<Self, P>
where
    Self: Sized,
    P: FnMut(&Self::Item) -> bool,
```

Provided. Stable since 1.0.0; const is nightly-only: `const_iter`.

Creates an iterator that [`skip`](#skip)s elements based on a predicate.

`skip_while()` takes a closure as an argument. It will call this
closure on each element of the iterator, and ignore elements
until it returns `false`.

After `false` is returned, `skip_while()`'s job is over, and the
rest of the elements are yielded.

### Examples

Basic usage:

```rust
let a = [-1i32, 0, 1];

let mut iter = a.into_iter().skip_while(|x| x.is_negative());

assert_eq!(iter.next(), Some(0));
assert_eq!(iter.next(), Some(1));
assert_eq!(iter.next(), None);
```

Because the closure passed to `skip_while()` takes a reference, and many
iterators iterate over references, this leads to a possibly confusing
situation, where the type of the closure argument is a double reference:

```rust
let s = &[-1, 0, 1];

let mut iter = s.iter().skip_while(|x| **x < 0); // need two *s!

assert_eq!(iter.next(), Some(&0));
assert_eq!(iter.next(), Some(&1));
assert_eq!(iter.next(), None);
```

Stopping after an initial `false`:

```rust
let a = [-1, 0, 1, -2];

let mut iter = a.into_iter().skip_while(|&x| x < 0);

assert_eq!(iter.next(), Some(0));
assert_eq!(iter.next(), Some(1));

// while this would have been false, since we already got a false,
// skip_while() isn't used any more
assert_eq!(iter.next(), Some(-2));

assert_eq!(iter.next(), None);
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L1375).
