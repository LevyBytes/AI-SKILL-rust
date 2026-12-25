# Enums with different kinds of variants

The `enum` keyword allows the creation of a type which may be one of a few
different variants. Any variant which is valid as a `struct` is also valid in
an `enum`.

The full example is in [enums-example.rs](../../../assets/by-example/enums-example.rs), 46 lines. It is marked `editable` upstream.

## Type aliases

If you use a type alias, you can refer to each enum variant via its alias.
This might be useful if the enum's name is too long or too generic, and you
want to rename it.

```rust,editable
enum VeryVerboseEnumOfThingsToDoWithNumbers {
    Add,
    Subtract,
}

// Creates a type alias
type Operations = VeryVerboseEnumOfThingsToDoWithNumbers;

fn main() {
    // We can refer to each variant via its alias, not its long and inconvenient
    // name.
    let x = Operations::Add;
}
```

The most common place you'll see this is in `impl` blocks using the `Self` alias.

```rust,editable
enum VeryVerboseEnumOfThingsToDoWithNumbers {
    Add,
    Subtract,
}

impl VeryVerboseEnumOfThingsToDoWithNumbers {
    fn run(&self, x: i32, y: i32) -> i32 {
        match self {
            Self::Add => x + y,
            Self::Subtract => x - y,
        }
    }
}
```

To learn more about enums and type aliases, you can read the
[stabilization report](https://github.com/rust-lang/rust/pull/61682/#issuecomment-502472847) from when this feature was stabilized into
Rust.

### See also:

[`match`](../flow-of-control/match.md), [`fn`](../functions/functions.md), and [`String`](../std-library-types/strings.md), ["Type alias enum variants" RFC](https://rust-lang.github.io/rfcs/2338-type-alias-enum-variants.html)

Source: [`enum`](https://doc.rust-lang.org/1.100.1/rust-by-example/custom_types/enum.html).
