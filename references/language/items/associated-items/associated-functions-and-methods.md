# Associated functions and methods

r[items.associated.fn]

r[items.associated.fn.intro]
*Associated functions* are [functions](../functions/functions.md) associated with a type.

r[items.associated.fn.decl]
An *associated function declaration* declares a signature for an associated function definition. It is written as a function item, except the function body is replaced with a `;`.

r[items.associated.name]
The identifier is the name of the function.

r[items.associated.same-signature]
The generics, parameter list, return type, and where clause of the associated function must be the same as the associated function declarations's.

r[items.associated.fn.def]
An *associated function definition* defines a function associated with another type. It is written the same as a [function item](../../type-system/types/function-item-types.md).

> [!NOTE]
> A common example is an associated function named `new` that returns a value of the type with which it is associated.

```rust
struct Struct {
    field: i32
}

impl Struct {
    fn new() -> Struct {
        Struct {
            field: 0i32
        }
    }
}

fn main () {
    let _struct = Struct::new();
}
```

r[items.associated.fn.qualified-self]
When the associated function is declared on a trait, the function can also be called with a [path](../../names/paths/simple-paths.md) that is a path to the trait appended by the name of the trait. When this happens, it is substituted for `<_ as Trait>::function_name`.

```rust
trait Num {
    fn from_i32(n: i32) -> Self;
}

impl Num for f64 {
    fn from_i32(n: i32) -> f64 { n as f64 }
}

// These 4 are all equivalent in this case.
let _: f64 = Num::from_i32(42);
let _: f64 = <_ as Num>::from_i32(42);
let _: f64 = <f64 as Num>::from_i32(42);
let _: f64 = f64::from_i32(42);
```

Source: [`associated-items`](https://doc.rust-lang.org/1.100.1/reference/items/associated-items.html#associated-functions-and-methods).
