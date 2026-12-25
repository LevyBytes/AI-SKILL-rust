# Rust 1.11.0 (2016-08-18): Stabilized APIs and Libraries

## Stabilized APIs

* [`BinaryHeap::append`](../../alloc/collections/binary-heap/binary-heap-struct/append.md)
* [`BTreeMap::append`](../../alloc/collections/btree-map/btree-map-struct/append.md)
* [`BTreeMap::split_off`](../../alloc/collections/btree-map/btree-map-struct/split-off.md)
* [`BTreeSet::append`](../../alloc/collections/btree-set/btree-set-struct/append.md)
* [`BTreeSet::split_off`](../../alloc/collections/btree-set/btree-set-struct/split-off.md)
* [`f32::to_degrees`](../../core/primitive-types/float-types/to-degrees-and-to-radians.md#to_degrees)
  (in libcore - previously stabilized in libstd)
* [`f32::to_radians`](../../core/primitive-types/float-types/to-degrees-and-to-radians.md#to_radians)
  (in libcore - previously stabilized in libstd)
* [`f64::to_degrees`](../../core/primitive-types/float-types/to-degrees-and-to-radians.md#to_degrees)
  (in libcore - previously stabilized in libstd)
* [`f64::to_radians`](../../core/primitive-types/float-types/to-degrees-and-to-radians.md#to_radians)
  (in libcore - previously stabilized in libstd)
* [`Iterator::sum`](../../core/iter/iterator-trait/folding/sum-and-product.md#sum)
* [`Iterator::product`](../../core/iter/iterator-trait/folding/sum-and-product.md#product)
* [`Cell::get_mut`](../../core/cell/cell-struct/get-mut.md)
* [`RefCell::get_mut`](../../core/cell/ref-cell-struct/get-mut.md)

## Libraries

* [The `thread_local!` macro supports multiple definitions in a single
   invocation, and can apply attributes](https://github.com/rust-lang/rust/pull/34077)
* [`Cow` implements `Default`](https://github.com/rust-lang/rust/pull/34305)
* [`Wrapping` implements binary, octal, lower-hex and upper-hex
  `Display` formatting](https://github.com/rust-lang/rust/pull/34190)
* [The range types implement `Hash`](https://github.com/rust-lang/rust/pull/34180)
* [`lookup_host` ignores unknown address types](https://github.com/rust-lang/rust/pull/34067)
* [`assert_eq!` accepts a custom error message, like `assert!` does](https://github.com/rust-lang/rust/pull/33976)
* [The main thread is now called "main" instead of "&lt;main&gt;"](https://github.com/rust-lang/rust/pull/33803)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
