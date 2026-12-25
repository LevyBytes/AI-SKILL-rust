# Zero-variant enums

r[items.enum.empty]

r[items.enum.empty.intro]
Enums with zero variants are known as *zero-variant enums*. As they have no valid values, they cannot be instantiated.

```rust
enum ZeroVariants {}
```

r[items.enum.empty.uninhabited]
Zero-variant enums are equivalent to the [never type](../../type-system/types/never-type.md), but they cannot be coerced into other types.

```rust,compile_fail
# enum ZeroVariants {}
let x: ZeroVariants = panic!();
let y: u32 = x; // mismatched type error
```

Source: [`enumerations`](https://doc.rust-lang.org/1.100.1/reference/items/enumerations.html#zero-variant-enums).
