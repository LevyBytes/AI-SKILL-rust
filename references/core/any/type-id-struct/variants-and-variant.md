# `TypeId`: `variants` and `variant`

## `variants`

```rust
pub const fn variants(self) -> usize
```

`impl TypeId`. Nightly-only: `type_info`.

Returns the number of variants of the type represented by this `TypeId`.

For enums, this is the number of variants. For structs and unions, this is always 1.

```rust
#![feature(type_info)]
use std::any::TypeId;

assert_eq!(const { TypeId::of::<Option<()>>().variants() }, 2);

struct Unit;
struct Point {
    x: u32,
    y: u32,
}
assert_eq!(const { TypeId::of::<Unit>().variants() }, 1);
assert_eq!(const { TypeId::of::<Point>().variants() }, 1);
assert_eq!(const { TypeId::of::<(f32, f32)>().variants() }, 1);
```

## `variant`

```rust
pub const fn variant(self, variant_index: usize) -> VariantId
```

`impl TypeId`. Nightly-only: `type_info`.

Returns the variant representing type at the given index of the type represented by this `TypeId`. Use it to
get the name of an enum variant or check whether it is non_exhaustive.

```rust
#![feature(type_info)]
use std::any::TypeId;

enum Enum {
    Unit,
    Tuple(u32, u64),
    #[non_exhaustive]
    Struct { x: u32, y: u32, z: String },
}
assert_eq!(const { TypeId::of::<Enum>().variant(1).name() }, "Tuple");
assert_eq!(const { TypeId::of::<Enum>().variant(2).name() }, "Struct");

assert_eq!(const { TypeId::of::<Enum>().variant(1).non_exhaustive() }, false);
assert_eq!(const { TypeId::of::<Enum>().variant(2).non_exhaustive() }, true);
```

The variant index refer to the source order index of a variant in a type.

Variant indexes are always `0..variant_count`, regardless of any custom discriminants that may have been defined.

```rust
enum Enum {
    Foo,  // variant index == 0
    Bar,  // variant index == 1
}
```

Calling variant on the TypeId for a struct will be treated as a compile-time error. The same
is true for out-of-bounds indexing on an enum.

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
    _ = TypeId::of::<Point>().variant(0); // error: cannot get the variant of a struct
    _ = TypeId::of::<Enum>().variant(10); // error: indexing out of bounds: the len is 3 but the index is 10
}
```

Source: [`type_info.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/type_info.rs#L356).
