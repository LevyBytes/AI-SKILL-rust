# `std::iter::once_with` and `OnceWith`: one element computed on demand

## `once_with`

```rust
pub fn once_with<A, F: FnOnce() -> A>(make: F) -> OnceWith<F>
```

`std::iter::once_with`, also `core::iter::once_with`. Stable since 1.43.0.

Creates an iterator that lazily generates a value exactly once by invoking
the provided closure.

This is commonly used to adapt a single value coroutine into a [`chain()`](../iterator-trait/adapting/chain.md) of
other kinds of iteration. Maybe you have an iterator that covers almost
everything, but you need an extra special case. Maybe you have a function
which works on iterators, but you only need to process one value.

Unlike [`once()`](once-function-and-struct.md#once), this function will lazily generate the value on request.

### Examples

Basic usage:

```rust
use std::iter;

// one is the loneliest number
let mut one = iter::once_with(|| 1);

assert_eq!(Some(1), one.next());

// just one, that's all we get
assert_eq!(None, one.next());
```

Chaining together with another iterator. Let's say that we want to iterate
over each file of the `.foo` directory, but also a configuration file,
`.foorc`:

```rust,no_run
use std::iter;
use std::fs;
use std::path::PathBuf;

let dirs = fs::read_dir(".foo").unwrap();

// we need to convert from an iterator of DirEntry-s to an iterator of
// PathBufs, so we use map
let dirs = dirs.map(|file| file.unwrap().path());

// now, our iterator just for our config file
let config = iter::once_with(|| PathBuf::from(".foorc"));

// chain the two iterators together into one big iterator
let files = dirs.chain(config);

// this will give us all of the files in .foo as well as .foorc
for f in files {
    println!("{f:?}");
}
```

## `OnceWith` struct

```rust
pub struct OnceWith<F> { /* private fields */ }
```

`std::iter::OnceWith`, also `core::iter::OnceWith`. Stable since 1.43.0.

An iterator that yields a single element of type `A` by
applying the provided closure `F: FnOnce() -> A`.

This `struct` is created by the [`once_with()`](#once_with) function.
See its documentation for more.

### Trait implementations

```rust
impl<F: Clone> Clone for OnceWith<F>
impl<F> Debug for OnceWith<F>
impl<A, F: FnOnce() -> A> Iterator for OnceWith<F>
impl<A, F: FnOnce() -> A> DoubleEndedIterator for OnceWith<F>
impl<A, F: FnOnce() -> A> ExactSizeIterator for OnceWith<F>
impl<A, F: FnOnce() -> A> FusedIterator for OnceWith<F>
impl<A, F: FnOnce() -> A> TrustedLen for OnceWith<F>
```

Source: [`once_with.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/sources/once_with.rs#L61).
