# `TypeId`: `field`

```rust
pub const fn field(self, variant_index: usize, field_index: usize) -> FieldId
```

`impl TypeId`. Nightly-only: `type_info`.

Returns the field representing type at the given index of the type represented by this `TypeId`.

```rust
#![feature(type_info)]
use std::any::TypeId;

struct Point {
    x: u32,
    y: u32,
}
assert_eq!(const { TypeId::of::<Point>().field(0, 0).type_id() }, TypeId::of::<u32>());
assert_eq!(const { TypeId::of::<Point>().field(0, 1).type_id() }, TypeId::of::<u32>());

enum Enum {
    Unit,
    Tuple(u32, u64),
    Struct { x: u32, y: u32, z: String },
}
assert_eq!(const { TypeId::of::<Enum>().field(1, 0).type_id() }, TypeId::of::<u32>());
assert_eq!(const { TypeId::of::<Enum>().field(2, 2).type_id() }, TypeId::of::<String>());
```

The variant index and field index refer to the source order index of a variant in a type and
the source order index of a field in a variant, respectively.

For enums, variant indexes are always `0..variant_count`, regardless of any custom discriminants that may have been defined.
`struct`s, `tuples`, and `unions`s are considered to have a single variant with variant index zero.

As for field indexes, they may not be the same as the layout order for `repr(Rust)` types, but they are for `repr(C)` types.

```rust
enum Enum {
    Foo,  // variant index == 0
    Bar { // variant index == 1
        a: (), // field index == 0 in `Bar`
        b: (), // field index == 1 in `Bar`
    }
}
```

Out-of-bounds indexing will be treated as a compile-time error.

```rust,compile_fail,E0080
# #![feature(type_info)]
# use std::any::TypeId;
#
# struct Point {
#     x: u32,
#     y: u32,
# }
# enum Enum {
#     Unit,
#     Tuple(u32, u64),
#     Struct { x: u32, y: u32, z: String },
# }
const {
    _ = TypeId::of::<Point>().field(0, 10); // error: indexing out of bounds: the len is 2 but the index is 10
    _ = TypeId::of::<Enum>().field(2, 10); // error: indexing out of bounds: the len is 3 but the index is 10
}
```

Source: [`type_info.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/type_info.rs#L553).
