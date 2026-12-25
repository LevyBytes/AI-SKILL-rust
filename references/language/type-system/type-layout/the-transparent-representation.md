# The `transparent` representation

r[layout.repr.transparent]

r[layout.repr.transparent.constraint-field]
The `transparent` representation can only be used on a [`struct`](../../items/structs.md) or an [`enum`](../../items/enumerations/enum-syntax-and-constructors.md) with a single variant that has:

- any number of fields with size 0 and alignment 1 (e.g. [`PhantomData<T>`](../../special-types-and-traits/smart-pointers-cells-and-markers.md#phantomdatat)), and
- at most one other field.

r[layout.repr.transparent.layout-abi]
Structs and enums with this representation have the same layout and ABI as the only non-size 0 non-alignment 1 field, if present, or unit otherwise.

This is different than the `C` representation because a struct with the `C` representation will always have the ABI of a `C` `struct` while, for example, a struct with the `transparent` representation with a primitive field will have the ABI of the primitive field.

r[layout.repr.transparent.constraint-exclusive]
Because this representation delegates type layout to another type, it cannot be used with any other representation.

Source: [`type-layout`](https://doc.rust-lang.org/1.100.1/reference/type-layout.html#the-transparent-representation).
