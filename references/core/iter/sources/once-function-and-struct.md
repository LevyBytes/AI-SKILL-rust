# `std::iter::once` and `Once`: an iterator with one element

## `once`

```rust
pub fn once<T>(value: T) -> Once<T>
```

`std::iter::once`, also `core::iter::once`. Stable since 1.2.0.

Creates an iterator that yields an element exactly once.

This is commonly used to adapt a single value into a [`chain()`](../iterator-trait/adapting/chain.md) of other
kinds of iteration. Maybe you have an iterator that covers almost
everything, but you need an extra special case. Maybe you have a function
which works on iterators, but you only need to process one value.

### Examples

Basic usage:

```rust
use std::iter;

// one is the loneliest number
let mut one = iter::once(1);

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

let dirs = fs::read_dir(".foo")?;

// we need to convert from an iterator of DirEntry-s to an iterator of
// PathBufs, so we use map
let dirs = dirs.map(|file| file.unwrap().path());

// now, our iterator just for our config file
let config = iter::once(PathBuf::from(".foorc"));

// chain the two iterators together into one big iterator
let files = dirs.chain(config);

// this will give us all of the files in .foo as well as .foorc
for f in files {
    println!("{f:?}");
}
# std::io::Result::Ok(())
```

## `Once` struct

```rust
pub struct Once<T> { /* private fields */ }
```

`std::iter::Once`, also `core::iter::Once`. Stable since 1.2.0.

An iterator that yields an element exactly once.

This `struct` is created by the [`once()`](#once) function. See its documentation for more.

### Trait implementations

```rust
impl<T: Clone> Clone for Once<T>
impl<T: Debug> Debug for Once<T>
impl<T> Iterator for Once<T>
impl<T> DoubleEndedIterator for Once<T>
impl<T> ExactSizeIterator for Once<T>
impl<T> TrustedLen for Once<T>
impl<T> FusedIterator for Once<T>
```

Source: [`once.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/sources/once.rs#L56).
