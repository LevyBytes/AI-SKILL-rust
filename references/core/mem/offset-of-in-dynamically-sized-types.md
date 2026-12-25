# `std::mem::offset_of`: fields in dynamically sized types

## Offsets of, and in, dynamically sized types

The field’s type must be [`Sized`](../marker/sized-meta-sized-and-pointee-sized-traits.md), but it may be located in a [dynamically sized](../../language/type-system/dynamically-sized-types.md) container.
If the field type is dynamically sized, then you cannot use `offset_of!` (since the field's
alignment, and therefore its offset, may also be dynamic) and must take the offset from an
actual pointer to the container instead.

```rust
# use core::mem;
# use core::fmt::Debug;
#[repr(C)]
pub struct Struct<T: ?Sized> {
    a: u8,
    b: T,
}

#[derive(Debug)]
#[repr(C, align(4))]
struct Align4(u32);

assert_eq!(mem::offset_of!(Struct<dyn Debug>, a), 0); // OK — Sized field
assert_eq!(mem::offset_of!(Struct<Align4>, b), 4); // OK — not DST

// assert_eq!(mem::offset_of!(Struct<dyn Debug>, b), 1);
// ^^^ error[E0277]: ... cannot be known at compilation time

// To obtain the offset of a !Sized field, examine a concrete value
// instead of using offset_of!.
let value: Struct<Align4> = Struct { a: 1, b: Align4(2) };
let ref_unsized: &Struct<dyn Debug> = &value;
let offset_of_b = unsafe {
    (&raw const ref_unsized.b).byte_offset_from_unsigned(ref_unsized)
};
assert_eq!(offset_of_b, 4);
```

If you need to obtain the offset of a field of a `!Sized` type, then, since the offset may
depend on the particular value being stored (in particular, `dyn Trait` values have a
dynamically-determined alignment), you must retrieve the offset from a specific reference
or pointer, and so you cannot use `offset_of!` to work without one.

Source: [`mem`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/mod.rs#L1669).
