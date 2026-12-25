# `std::collections`: `insert` does not replace an equal key

## Insert and complex keys

If we have a more complex key, calls to `insert` will
not update the value of the key. For example:

The full example is in [insert-and-complex-keys-example.rs](../../../assets/std/insert-and-complex-keys-example.rs), 41 lines.

Source: [`collections`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/mod.rs).
