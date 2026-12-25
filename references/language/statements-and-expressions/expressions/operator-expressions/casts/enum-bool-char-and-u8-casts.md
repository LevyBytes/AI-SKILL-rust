# Enum cast, primitive to integer cast and `u8` to `char` cast

## Enum cast

r[expr.as.enum]

r[expr.as.enum.discriminant]
Casts an enum to its discriminant, then uses a numeric cast if needed. Casting is limited to the following kinds of enumerations:

* [Unit-only enums](../../../../items/enumerations/field-less-enums-and-unit-only-enums.md)
* [Field-less enums](../../../../items/enumerations/field-less-enums-and-unit-only-enums.md) without [explicit discriminants](../../../../items/enumerations/explicit-and-implicit-discriminants.md), or where only unit-variants have explicit discriminants

```rust
enum Enum { A, B, C }
assert_eq!(Enum::A as i32, 0);
assert_eq!(Enum::B as i32, 1);
assert_eq!(Enum::C as i32, 2);
```

r[expr.as.enum.no-drop]
Casting is not allowed if the enum implements [`Drop`](../../../../../core/ops/drop-trait/drop-trait.md).

## Primitive to integer cast

r[expr.as.bool-char-as-int]

* `false` casts to `0`, `true` casts to `1`
* `char` casts to the value of the code point, then uses a numeric cast if needed.

```rust
assert_eq!(false as i32, 0);
assert_eq!(true as i32, 1);
assert_eq!('A' as i32, 65);
assert_eq!('Ö' as i32, 214);
```

## `u8` to `char` cast

r[expr.as.u8-as-char]

Casts to the `char` with the corresponding code point.

```rust
assert_eq!(65u8 as char, 'A');
assert_eq!(214u8 as char, 'Ö');
```

Source: [`operator-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/operator-expr.html#enum-cast).
