# `FieldId`: `type_id`, `name` and `offset`

## `type_id`

```rust
pub const fn type_id(self) -> TypeId
```

`impl FieldId`. Nightly-only: `type_info`.

Returns the `TypeId` of the actual field type.

```rust
#![feature(type_info)]
use std::any::TypeId;

struct Point {
    x: u32,
    y: u32,
}
assert_eq!(
    const { TypeId::of::<Point>().field(0, 0).type_id() },
    TypeId::of::<u32>()
);
```

## `name`

```rust
pub const fn name(self) -> &'static str
```

`impl FieldId`. Nightly-only: `type_info`.

Returns the name of the field.

```rust
#![feature(type_info)]
use std::any::TypeId;

struct Point {
    x: u32,
    y: u32,
}
assert_eq!(
    const { TypeId::of::<Point>().field(0, 0).name() },
    "x",
);
```

## `offset`

```rust
pub const fn offset(self) -> usize
```

`impl FieldId`. Nightly-only: `type_info`.

Returns the offset of the field wrt to its containing type.

```rust
#![feature(type_info)]
use std::any::TypeId;

#[repr(C)]
struct Point {
    x: u32,
    y: u32,
}
assert_eq!(
    const { TypeId::of::<Point>().field(0, 1).offset() },
    4,
);
```

Source: [`type_info.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/type_info.rs#L745).
