# Field-less enums and unit-only enums, and building variants

In this example, `Cat` is a _struct-like enum variant_, whereas `Dog` is simply called an enum variant.

r[items.enum.fieldless]
An enum where no constructors contain fields is called a *field-less enum*. For example, this is a fieldless enum:

```rust
enum Fieldless {
    Tuple(),
    Struct{},
    Unit,
}
```

r[items.enum.unit-only]
If a field-less enum only contains unit variants, the enum is called an *unit-only enum*. For example:

```rust
enum Enum {
    Foo = 3,
    Bar = 2,
    Baz = 1,
}
```

r[items.enum.constructor-names]
Variant constructors are similar to [struct](../structs.md) definitions, and can be referenced by a path from the enumeration name, including in [use declarations](../use-declarations/use-declarations.md).

r[items.enum.constructor-namespace]
Each variant defines its type in the [type namespace](../../names/namespaces.md), though that type cannot be used as a type specifier. Tuple-like and unit-like variants also define a constructor in the [value namespace](../../names/namespaces.md).

r[items.enum.struct-expr]
A struct-like variant can be instantiated with a [struct expression](../../statements-and-expressions/expressions/struct-expressions.md).

r[items.enum.tuple-expr]
A tuple-like variant can be instantiated with a [call expression](../../statements-and-expressions/expressions/call-expressions.md) or a [struct expression](../../statements-and-expressions/expressions/struct-expressions.md).

r[items.enum.path-expr]
A unit-like variant can be instantiated with a [path expression](../../statements-and-expressions/expressions/path-expressions.md) or a [struct expression](../../statements-and-expressions/expressions/struct-expressions.md). For example:

```rust
enum Examples {
    UnitLike,
    TupleLike(i32),
    StructLike { value: i32 },
}

use Examples::*; // Creates aliases to all variants.
let x = UnitLike; // Path expression of the const item.
let x = UnitLike {}; // Struct expression.
let y = TupleLike(123); // Call expression.
let y = TupleLike { 0: 123 }; // Struct expression using integer field names.
let z = StructLike { value: 123 }; // Struct expression.
```

Source: [`enumerations`](https://doc.rust-lang.org/1.100.1/reference/items/enumerations.html).
