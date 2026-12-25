# `repr(transparent)`

`#[repr(transparent)]` can only be used on a struct or single-variant enum that has a single non-zero-sized field (there may be additional zero-sized fields).
The effect is that the layout and ABI of the whole struct/enum is guaranteed to be the same as that one field.

> NOTE: There's a `transparent_unions` nightly feature to apply `repr(transparent)` to unions,
> but it hasn't been stabilized due to design concerns. See the [tracking issue](https://github.com/rust-lang/rust/issues/60405) for more details.

The goal is to make it possible to transmute between the single field and the
struct/enum. An example of that is [`UnsafeCell`](../../core/cell/unsafe-cell-struct/unsafe-cell-struct.md), which can be transmuted into
the type it wraps ([`UnsafeCell`](../../core/cell/unsafe-cell-struct/unsafe-cell-struct.md) also uses the unstable [no_niche](https://github.com/rust-lang/rust/pull/68491),
so its ABI is not actually guaranteed to be the same when nested in other types).

Also, passing the struct/enum through FFI where the inner field type is expected on
the other side is guaranteed to work. In particular, this is necessary for
`struct Foo(f32)` or `enum Foo { Bar(f32) }` to always have the same ABI as `f32`.

This repr is only considered part of the public ABI of a type if either the single
field is `pub`, or if its layout is documented in prose. Otherwise, the layout should
not be relied upon by other crates.

More details are in the [RFC 1758](https://github.com/rust-lang/rfcs/blob/master/text/1758-repr-transparent.md) and the [RFC 2645](https://rust-lang.github.io/rfcs/2645-transparent-unions.html).

Source: [`other-reprs`](https://doc.rust-lang.org/1.100.1/nomicon/other-reprs.html#reprtransparent).
