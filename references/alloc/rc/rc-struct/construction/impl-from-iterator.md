# `Rc`: collecting an iterator into `Rc<[T]>`

```rust
impl<T> FromIterator<T> for Rc<[T]> {
    fn from_iter<I: IntoIterator<Item = T>>(iter: I) -> Self;
}
```

Stable since 1.37.0.

Takes each element in the `Iterator` and collects it into an `Rc<[T]>`.

## Performance characteristics

### The general case

In the general case, collecting into `Rc<[T]>` is done by first
collecting into a `Vec<T>`. That is, when writing the following:

```rust
# use std::rc::Rc;
let evens: Rc<[u8]> = (0..10).filter(|&x| x % 2 == 0).collect();
# assert_eq!(&*evens, &[0, 2, 4, 6, 8]);
```

this behaves as if we wrote:

```rust
# use std::rc::Rc;
let evens: Rc<[u8]> = (0..10).filter(|&x| x % 2 == 0)
    .collect::<Vec<_>>() // The first set of allocations happens here.
    .into(); // A second allocation for `Rc<[T]>` happens here.
# assert_eq!(&*evens, &[0, 2, 4, 6, 8]);
```

This will allocate as many times as needed for constructing the `Vec<T>`
and then it will allocate once for turning the `Vec<T>` into the `Rc<[T]>`.

### Iterators of known length

When your `Iterator` implements `TrustedLen` and is of an exact size,
a single allocation will be made for the `Rc<[T]>`. For example:

```rust
# use std::rc::Rc;
let evens: Rc<[u8]> = (0..10).collect(); // Just a single allocation happens here.
# assert_eq!(&*evens, &*(0..10).collect::<Vec<_>>());
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L3198).
