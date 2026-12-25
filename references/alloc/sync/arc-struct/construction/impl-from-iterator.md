# `Arc`: collecting an iterator into `Arc<[T]>`

```rust
impl<T> FromIterator<T> for Arc<[T]> {
    fn from_iter<I: IntoIterator<Item = T>>(iter: I) -> Self;
}
```

Stable since 1.37.0.

Takes each element in the `Iterator` and collects it into an `Arc<[T]>`.

## Performance characteristics

### The general case

In the general case, collecting into `Arc<[T]>` is done by first
collecting into a `Vec<T>`. That is, when writing the following:

```rust
# use std::sync::Arc;
let evens: Arc<[u8]> = (0..10).filter(|&x| x % 2 == 0).collect();
# assert_eq!(&*evens, &[0, 2, 4, 6, 8]);
```

this behaves as if we wrote:

```rust
# use std::sync::Arc;
let evens: Arc<[u8]> = (0..10).filter(|&x| x % 2 == 0)
    .collect::<Vec<_>>() // The first set of allocations happens here.
    .into(); // A second allocation for `Arc<[T]>` happens here.
# assert_eq!(&*evens, &[0, 2, 4, 6, 8]);
```

This will allocate as many times as needed for constructing the `Vec<T>`
and then it will allocate once for turning the `Vec<T>` into the `Arc<[T]>`.

### Iterators of known length

When your `Iterator` implements `TrustedLen` and is of an exact size,
a single allocation will be made for the `Arc<[T]>`. For example:

```rust
# use std::sync::Arc;
let evens: Arc<[u8]> = (0..10).collect(); // Just a single allocation happens here.
# assert_eq!(&*evens, &*(0..10).collect::<Vec<_>>());
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L4291).
