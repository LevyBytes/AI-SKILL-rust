# Accessing discriminant: `mem::discriminant`, `as` casts and pointer casts

## Via `mem::discriminant`

r[items.enum.discriminant.access-opaque]

[`std::mem::discriminant`](../../../core/mem/discriminant-function.md) returns an opaque reference to the discriminant of an enum value which can be compared. This cannot be used to get the value of the discriminant.

## Casting

r[items.enum.discriminant.coercion]

r[items.enum.discriminant.coercion.intro]
If an enumeration is [unit-only](field-less-enums-and-unit-only-enums.md) (with no tuple and struct variants), then its discriminant can be directly accessed with a [numeric cast](../../statements-and-expressions/expressions/operator-expressions/casts/numeric-casts-between-integers-and-from-floats.md); e.g.:

```rust
enum Enum {
    Foo,
    Bar,
    Baz,
}

assert_eq!(0, Enum::Foo as isize);
assert_eq!(1, Enum::Bar as isize);
assert_eq!(2, Enum::Baz as isize);
```

r[items.enum.discriminant.coercion.fieldless]
[Field-less enums](field-less-enums-and-unit-only-enums.md) can be cast if they do not have explicit discriminants, or where only unit variants are explicit.

```rust
enum Fieldless {
    Tuple(),
    Struct{},
    Unit,
}

assert_eq!(0, Fieldless::Tuple() as isize);
assert_eq!(1, Fieldless::Struct{} as isize);
assert_eq!(2, Fieldless::Unit as isize);

#[repr(u8)]
enum FieldlessWithDiscriminants {
    First = 10,
    Tuple(),
    Second = 20,
    Struct{},
    Unit,
}

assert_eq!(10, FieldlessWithDiscriminants::First as u8);
assert_eq!(11, FieldlessWithDiscriminants::Tuple() as u8);
assert_eq!(20, FieldlessWithDiscriminants::Second as u8);
assert_eq!(21, FieldlessWithDiscriminants::Struct{} as u8);
assert_eq!(22, FieldlessWithDiscriminants::Unit as u8);
```

## Pointer casting

r[items.enum.discriminant.access-memory]

If the enumeration specifies a [primitive representation](../../type-system/type-layout/primitive-representations-of-enums.md), then the discriminant may be reliably accessed via unsafe pointer casting:

```rust
#[repr(u8)]
enum Enum {
    Unit,
    Tuple(bool),
    Struct{a: bool},
}

impl Enum {
    fn discriminant(&self) -> u8 {
        unsafe { *(self as *const Self as *const u8) }
    }
}

let unit_like = Enum::Unit;
let tuple_like = Enum::Tuple(true);
let struct_like = Enum::Struct{a: false};

assert_eq!(0, unit_like.discriminant());
assert_eq!(1, tuple_like.discriminant());
assert_eq!(2, struct_like.discriminant());
```

Source: [`enumerations`](https://doc.rust-lang.org/1.100.1/reference/items/enumerations.html#accessing-discriminant).
