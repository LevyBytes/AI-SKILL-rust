# `slice`: `get_disjoint_unchecked_mut`

```rust
pub unsafe fn get_disjoint_unchecked_mut<I, const N: usize>(
    &mut self,
    indices: [I; N],
) -> [&mut I::Output; N]
where
    I: GetDisjointMutIndex + SliceIndex<Self>,
```

`impl<T> [T]`. Stable since 1.86.0.

Returns mutable references to many indices at once, without doing any checks.

An index can be either a `usize`, a [`Range`](../../../ops/ranges/range-struct/range-struct.md) or a [`RangeInclusive`](../../../ops/ranges/range-inclusive-struct/range-inclusive-struct.md). Note
that this method takes an array, so all indices must be of the same type.
If passed an array of `usize`s this method gives back an array of mutable references
to single elements, while if passed an array of ranges it gives back an array of
mutable references to slices.

For a safe alternative see [`get_disjoint_mut`](get-disjoint-mut.md).

## Safety

Calling this method with overlapping or out-of-bounds indices is *[undefined behavior](../../../../language/unsafety/behavior-considered-undefined.md)*
even if the resulting references are not used.

## Examples

```rust
let x = &mut [1, 2, 4];

unsafe {
    let [a, b] = x.get_disjoint_unchecked_mut([0, 2]);
    *a *= 10;
    *b *= 100;
}
assert_eq!(x, &[10, 2, 400]);

unsafe {
    let [a, b] = x.get_disjoint_unchecked_mut([0..1, 1..3]);
    a[0] = 8;
    b[0] = 88;
    b[1] = 888;
}
assert_eq!(x, &[8, 88, 888]);

unsafe {
    let [a, b] = x.get_disjoint_unchecked_mut([1..=2, 0..=0]);
    a[0] = 11;
    a[1] = 111;
    b[0] = 1;
}
assert_eq!(x, &[1, 11, 111]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L5162).
