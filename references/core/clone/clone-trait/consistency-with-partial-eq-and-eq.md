# `Clone`: consistency with `PartialEq`, `Eq` and `Hash`

## `Clone` and `PartialEq`/`Eq`

`Clone` is intended for the duplication of objects. Consequently, when implementing
both `Clone` and [`PartialEq`](../../cmp/partial-eq-trait/partial-eq-trait.md), the following property is expected to hold:

```text
x == x -> x.clone() == x
```

In other words, if an object compares equal to itself,
its clone must also compare equal to the original.

For types that also implement [`Eq`](../../cmp/eq-trait-and-derive.md) – for which `x == x` always holds –
this implies that `x.clone() == x` must always be true.
Standard library collections such as
[`HashMap`](../../../std/collections/hash-map/hash-map-struct/hash-map-struct.md), [`HashSet`](../../../std/collections/hash-set/hash-set-struct/hash-set-struct.md), [`BTreeMap`](../../../alloc/collections/btree-map/btree-map-struct/btree-map-struct.md), [`BTreeSet`](../../../alloc/collections/btree-set/btree-set-struct/btree-set-struct.md) and [`BinaryHeap`](../../../alloc/collections/binary-heap/binary-heap-struct/binary-heap-struct.md)
rely on their keys respecting this property for correct behavior.
Furthermore, these collections require that cloning a key preserves the outcome of the
[`Hash`](../../hash/hash-trait/hash-macro.md) and [`Ord`](../../cmp/ord-trait/ord-trait-and-corollaries.md) methods. Thankfully, this follows automatically from `x.clone() == x`
if `Hash` and `Ord` are correctly implemented according to their own requirements.

When deriving both `Clone` and [`PartialEq`](../../cmp/partial-eq-trait/partial-eq-trait.md) using `#[derive(Clone, PartialEq)]`
or when additionally deriving [`Eq`](../../cmp/eq-trait-and-derive.md) using `#[derive(Clone, PartialEq, Eq)]`,
then this property is automatically upheld – provided that it is satisfied by
the underlying types.

Violating this property is a logic error. The behavior resulting from a logic error is not
specified, but users of the trait must ensure that such logic errors do *not* result in
undefined behavior. This means that `unsafe` code **must not** rely on this property
being satisfied.

Source: [`clone.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/clone.rs#L194).
