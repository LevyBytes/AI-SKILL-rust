# Encoding and decoding arena allocated types, `Ty` shorthands and `DefId`

## Encoding and Decoding arena allocated types

rustc has a lot of [arena allocated types](../memory-management-in-rustc.md).
Deserializing these types isn't possible without access to the arena that they need to be allocated on.
The [`TyDecoder`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/codec/trait.TyDecoder.html) and [`TyEncoder`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/codec/trait.TyEncoder.html) traits are subtraits of [`Decoder`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_serialize/trait.Decoder.html) and [`Encoder`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_serialize/trait.Encoder.html) that allow access to a [`TyCtxt`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.TyCtxt.html).

Types which contain `arena` allocated types can then bound the type parameter of their
[`Encodable`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_serialize/trait.Encodable.html) and [`Decodable`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_serialize/trait.Decodable.html) implementations with these traits.
For example

```rust,ignore
impl<'tcx, D: TyDecoder<'tcx>> Decodable<D> for MyStruct<'tcx> {
    /* ... */
}
```

The [`TyEncodable`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_macros/derive.TyEncodable.html) and [`TyDecodable`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_macros/derive.TyDecodable.html) [derive macros](encodable-and-decodable.md#derive-macros) will expand to such
an implementation.

Decoding the actual `arena` allocated type is harder, because some of the
implementations can't be written due to the [orphan rules](../../../language/items/implementations/trait-implementations-and-the-orphan-rule.md#orphan-rules). To work around this,
the [`RefDecodable`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/codec/trait.RefDecodable.html) trait is defined in [`rustc_middle`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/index.html). This can then be
implemented for any type. The `TyDecodable` macro will call `RefDecodable` to
decode references, but various generic code needs types to actually be
`Decodable` with a specific decoder.

For interned types instead of manually implementing `RefDecodable`, using a new
type wrapper, like [`ty::Predicate`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/predicate/struct.Predicate.html) and manually implementing `Encodable` and
`Decodable` may be simpler.

## Shorthands

`Ty` can be deeply recursive, if each `Ty` was encoded naively then crate
metadata would be very large. To handle this, each `TyEncoder` has a cache of
locations in its output where it has serialized types. If a type being encoded
is in the cache, then instead of serializing the type as usual, the byte offset
within the file being written is encoded instead. A similar scheme is used for
`ty::Predicate`.

## Specialization

A few types, most notably `DefId`, need to have different implementations for
different `Encoder`s. This is currently handled by ad-hoc specializations, for
example: `DefId` has a `default` implementation of `Encodable<E>` and a
specialized one for `Encodable<CacheEncoder>`.

Source: [`serialization`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/serialization.md#encoding-and-decoding-arena-allocated-types).
