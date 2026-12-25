# Field struct expression and functional update syntax `..base`

## Field struct expression

r[expr.struct.field]

r[expr.struct.field.intro]
A struct expression with fields enclosed in curly braces allows you to specify the value for each individual field in any order. The field name is separated from its value with a colon.

r[expr.struct.field.union-constraint]
A value of a [union](../../items/unions/unions.md) type can only be created using this syntax, and it must specify exactly one field.

## Functional update syntax

r[expr.struct.update]

r[expr.struct.update.intro]
A struct expression that constructs a value of a struct type can terminate with the syntax `..` followed by an expression to denote a functional update.

r[expr.struct.update.base-same-type]
The expression following `..` (the base) must have the same struct type as the new struct type being formed.

r[expr.struct.update.fields]
The entire expression uses the given values for the fields that were specified and moves or copies the remaining fields from the base expression.

r[expr.struct.update.visibility-constraint]
As with all struct expressions, all of the fields of the struct must be [visible](../../names/visibility-and-privacy.md), even those not explicitly named.

```rust
# struct Point3d { x: i32, y: i32, z: i32 }
let mut base = Point3d {x: 1, y: 2, z: 3};
let y_ref = &mut base.y;
Point3d {y: 0, z: 10, .. base}; // OK, only base.x is accessed
drop(y_ref);
```

r[expr.struct.brace-restricted-positions]
Struct expressions can't be used directly in a [loop](loop-expressions/loops-and-infinite-loops.md) or [if](if-expressions/if-conditions-and-branches.md) expression's head, or in the [scrutinee](../../appendices/glossary/expression-statement-scrutinee-and-turbofish.md#scrutinee) of an [if let](if-expressions/if-let-patterns.md#if-let-patterns) or [match](match-expressions/scrutinee-and-arms.md) expression. However, struct expressions can be used in these situations if they are within another expression, for example inside [parentheses](grouped-expressions.md).

r[expr.struct.tuple-field]
The field names can be decimal integer values to specify indices for constructing tuple structs. This can be used with base structs to fill out the remaining indices not specified:

```rust
struct Color(u8, u8, u8);
let c1 = Color(0, 0, 0);  // Typical way of creating a tuple struct.
let c2 = Color{0: 255, 1: 127, 2: 0};  // Specifying fields by index.
let c3 = Color{1: 0, ..c2};  // Fill out all other fields using a base struct.
```

### Struct field init shorthand

r[expr.struct.field.named]

When initializing a data structure (struct, enum, union) with named (but not numbered) fields, it is allowed to write `fieldname` as a shorthand for `fieldname: fieldname`. This allows a compact syntax with less duplication. For example:

```rust
# struct Point3d { x: i32, y: i32, z: i32 }
# let x = 0;
# let y_value = 0;
# let z = 0;
Point3d { x: x, y: y_value, z: z };
Point3d { x, y: y_value, z };
```

Source: [`struct-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/struct-expr.html#field-struct-expression).
