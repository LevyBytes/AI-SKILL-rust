# Extern Types

There is [an accepted RFC](https://github.com/rust-lang/rfcs/blob/master/text/1861-extern-types.md) to add proper types with an unknown size,
called *extern types*, which would let Rust developers model things like C's `void*`
and other "declared but never defined" types more accurately. However as of
Rust 2018, [the feature is stuck in limbo over how `size_of_val::<MyExternType>()`
should behave](https://github.com/rust-lang/rust/issues/43467).

Source: [`exotic-sizes`](https://doc.rust-lang.org/1.100.1/nomicon/exotic-sizes.html#extern-types).
