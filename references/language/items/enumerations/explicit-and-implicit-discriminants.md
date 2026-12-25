# Discriminants: representation, explicit and implicit values

r[items.enum.discriminant]

r[items.enum.discriminant.intro]
Each enum instance has a _discriminant_: an integer logically associated to it that is used to determine which variant it holds.

r[items.enum.discriminant.type]
Enums without a [primitive representation](../../type-system/type-layout/primitive-representations-of-enums.md) have discriminants of type `isize`. However, the compiler may use a smaller type or another means of distinguishing variants in the actual memory layout.

```rust
# use core::mem::size_of;
enum E {
    V1 = 0isize, // OK: `isize` is the discriminant type.
    V2,
}

assert!(size_of::<E>() <= size_of::<isize>());
```

```rust,compile_fail,E0308
enum E {
    V = 0u8, // ERROR: Expected `isize`, found `u8`.
}
```

r[items.enum.discriminant.type-primitive]
Enums with a [primitive representation](../../type-system/type-layout/primitive-representations-of-enums.md) have discriminants of the type named by the representation. This also applies to enums that combine the `C` representation with a primitive representation (see [layout.repr.primitive-c](../../type-system/type-layout/combining-primitive-representations-with-repr-c.md)).

```rust
#[repr(u8)]
enum E {
    V = 0u8, // OK: `u8` is the discriminant type.
}
```

```rust,compile_fail,E0308
#[repr(u8)]
enum E {
    V = 0isize, // ERROR: Expected `u8`, found `isize`.
}
```

## Assigning discriminant values: Explicit discriminants

r[items.enum.discriminant.explicit]

r[items.enum.discriminant.explicit.intro]
In two circumstances, the discriminant of a variant may be explicitly set by following the variant name with `=` and a [constant expression](../../constant-evaluation/constant-expressions.md#constant-expressions):

r[items.enum.discriminant.explicit.unit-only]

1. if the enumeration is "[unit-only](field-less-enums-and-unit-only-enums.md)".

r[items.enum.discriminant.explicit.primitive-repr]
2. if a [primitive representation](../../type-system/type-layout/primitive-representations-of-enums.md) is used. For example:

   ```rust
   #[repr(u8)]
   enum Enum {
       Unit = 3,
       Tuple(u16),
       Struct {
           a: u8,
           b: u16,
       } = 1,
   }
   ```

## Implicit discriminants

r[items.enum.discriminant.implicit]

If a discriminant for a variant is not specified, then it is set to one higher than the discriminant of the previous variant in the declaration. If the discriminant of the first variant in the declaration is unspecified, then it is set to zero.

```rust
enum Foo {
    Bar,            // 0
    Baz = 123,      // 123
    Quux,           // 124
}

let baz_discriminant = Foo::Baz as u32;
assert_eq!(baz_discriminant, 123);
```

Source: [`enumerations`](https://doc.rust-lang.org/1.100.1/reference/items/enumerations.html#discriminants).
