# `TypeId`: `fields`

```rust
pub const fn fields(self, variant_index: usize) -> usize
```

`impl TypeId`. Nightly-only: `type_info`.

Returns the number of fields at the given `variant_index` of the type represented by this `TypeId`.

```rust
#![feature(type_info)]
use std::any::TypeId;

assert_eq!(const { TypeId::of::<u32>().fields(0) }, 0);

struct Point {
    x: u32,
    y: u32,
}
assert_eq!(const { TypeId::of::<Point>().fields(0) }, 2);

enum Enum {
    Unit,
    Tuple(u32, u64),
    Struct { x: u32, y: u32, z: String },
}
assert_eq!(const { TypeId::of::<Enum>().fields(0) }, 0);
assert_eq!(const { TypeId::of::<Enum>().fields(1) }, 2);
assert_eq!(const { TypeId::of::<Enum>().fields(2) }, 3);
```

The variant index refers to the source order index of a variant in a type.

For enums, these are always `0..variant_count`, regardless of any custom discriminants that may have been defined.
`struct`s, `tuples`, and `unions`s are considered to have a single variant with variant index zero.

```rust
enum Number {
    Seven = 7, // variant index == 0
    Six = 6,   // variant index == 1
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
    _ = TypeId::of::<Point>().fields(10); // error: indexing out of bounds: the len is 2 but the index is 10
    _ = TypeId::of::<Enum>().fields(10); // error: indexing out of bounds: the len is 3 but the index is 10
}
```

Source: [`type_info.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/type_info.rs#L486).
