# `Hasher`: `write_length_prefix`

```rust
fn write_length_prefix(&mut self, len: usize)
```

Provided. Nightly-only: `hasher_prefixfree_extras`.

Writes a length prefix into this hasher, as part of being prefix-free.

If you're implementing [`Hash`](../hash-trait/hash-trait.md) for a custom collection, call this before
writing its contents to this `Hasher`.  That way
`(collection![1, 2, 3], collection![4, 5])` and
`(collection![1, 2], collection![3, 4, 5])` will provide different
sequences of values to the `Hasher`

The `impl<T> Hash for [T]` includes a call to this method, so if you're
hashing a slice (or array or vector) via its `Hash::hash` method,
you should **not** call this yourself.

This method is only for providing domain separation.  If you want to
hash a `usize` that represents part of the *data*, then it's important
that you pass it to [`Hasher::write_usize`](writing-unsigned-integers.md#write_usize) instead of to this method.

## Examples

```rust
#![feature(hasher_prefixfree_extras)]
# // Stubs to make the `impl` below pass the compiler
# #![allow(non_local_definitions)]
# struct MyCollection<T>(Option<T>);
# impl<T> MyCollection<T> {
#     fn len(&self) -> usize { todo!() }
# }
# impl<'a, T> IntoIterator for &'a MyCollection<T> {
#     type Item = T;
#     type IntoIter = std::iter::Empty<T>;
#     fn into_iter(self) -> Self::IntoIter { todo!() }
# }

use std::hash::{Hash, Hasher};
impl<T: Hash> Hash for MyCollection<T> {
    fn hash<H: Hasher>(&self, state: &mut H) {
        state.write_length_prefix(self.len());
        for elt in self {
            elt.hash(state);
        }
    }
}
```

## Note to Implementers

If you've decided that your `Hasher` is willing to be susceptible to
Hash-DoS attacks, then you might consider skipping hashing some or all
of the `len` provided in the name of increased performance.

Source: [`hash`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/hash/mod.rs#L483).
