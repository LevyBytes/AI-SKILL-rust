# Printing with `Display` and `{}`

`fmt::Debug` hardly looks compact and clean, so it is often advantageous to
customize the output appearance. This is done by manually implementing
[`fmt::Display`](../../alloc/fmt/module-and-basic-usage.md), which uses the `{}` print marker. Implementing it
looks like this:

```rust
// Import (via `use`) the `fmt` module to make it available.
use std::fmt;

// Define a structure for which `fmt::Display` will be implemented. This is
// a tuple struct named `Structure` that contains an `i32`.
struct Structure(i32);

// To use the `{}` marker, the trait `fmt::Display` must be implemented
// manually for the type.
impl fmt::Display for Structure {
    // This trait requires `fmt` with this exact signature.
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        // Write strictly the first element into the supplied output
        // stream: `f`. Returns `fmt::Result` which indicates whether the
        // operation succeeded or failed. Note that `write!` uses syntax which
        // is very similar to `println!`.
        write!(f, "{}", self.0)
    }
}
```

`fmt::Display` may be cleaner than `fmt::Debug` but this presents
a problem for the `std` library. How should ambiguous types be displayed?
For example, if the `std` library implemented a single style for all
`Vec<T>`, what style should it be? Would it be either of these two?

* `Vec<path>`: `/:/etc:/home/username:/bin` (split on `:`)
* `Vec<number>`: `1,2,3` (split on `,`)

No, because there is no ideal style for all types and the `std` library
doesn't presume to dictate one. `fmt::Display` is not implemented for `Vec<T>`
or for any other generic containers. `fmt::Debug` must then be used for these
generic cases.

This is not a problem though because for any new *container* type which is
*not* generic, `fmt::Display` can be implemented.

The full example is in [display-example.rs](../../../assets/by-example/display-example.rs), 55 lines. It is marked `editable` upstream.

So, `fmt::Display` has been implemented but `fmt::Binary` has not, and therefore
cannot be used. `std::fmt` has many such [`traits`](../../alloc/fmt/formatting-traits.md#formatting-traits) and each requires
its own implementation. This is detailed further in [`std::fmt`](../../alloc/fmt/module-and-basic-usage.md).

## Activity

After checking the output of the above example, use the `Point2D` struct as a
guide to add a `Complex` struct to the example. When printed in the same
way, the output should be:

```txt
Display: 3.3 +7.2i
Debug: Complex { real: 3.3, imag: 7.2 }

Display: 4.7 -2.3i
Debug: Complex { real: 4.7, imag: -2.3 }
```

Bonus: Add a space after the `+`/`-` signs.

Hints in case you get stuck:

- Check the documentation for [`Sign/#/0`](../../alloc/fmt/sign-alternate-form-and-zero-padding.md#sign0) in `std::fmt`.
- Bonus: Check [`if`-`else`](../flow-of-control/if-else.md) branching and the [`abs`](../../core/primitive-types/float-types/abs.md) function.

## See also:

[`derive`](../traits/derive.md), [`std::fmt`](../../alloc/fmt/module-and-basic-usage.md), [`macros`](../macro-rules/macro-rules.md), [`struct`](../custom-types/structures.md),
[`trait`](../../alloc/fmt/formatting-traits.md#formatting-traits), and [`use`](../modules/the-use-declaration.md)

Source: [`print_display`](https://doc.rust-lang.org/1.100.1/rust-by-example/hello/print/print_display.html).
