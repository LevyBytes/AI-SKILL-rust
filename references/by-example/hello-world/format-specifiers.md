# Formatting with `{}`, `{:X}` and `{:o}`

We've seen that formatting is specified via a *format string*:

* `format!("{}", foo)` -> `"3735928559"`
* `format!("0x{:X}", foo)` -> [`"0xDEADBEEF"`](https://en.wikipedia.org/wiki/Deadbeef#Magic_debug_values)
* `format!("0o{:o}", foo)` -> `"0o33653337357"`

The same variable (`foo`) can be formatted differently depending on which
*argument type* is used: `X` vs `o` vs *unspecified*.

This formatting functionality is implemented via traits, and there is one trait
for each argument type. The most common formatting trait is `Display`, which
handles cases where the argument type is left unspecified: `{}` for instance.

The full example is in [format-specifiers-example.rs](../../../assets/by-example/format-specifiers-example.rs), 48 lines. It is marked `editable` upstream.

You can view a [full list of formatting traits](../../alloc/fmt/formatting-traits.md#formatting-traits) and their argument
types in the [`std::fmt`](../../alloc/fmt/module-and-basic-usage.md) documentation.

## Activity

Add an implementation of the `fmt::Display` trait for the `Color` struct above
so that the output displays as:

```text
RGB (128, 255, 90) 0x80FF5A
RGB (0, 3, 254) 0x0003FE
RGB (0, 0, 0) 0x000000
```

Two hints if you get stuck:

* You [may need to list each color more than once](../../alloc/fmt/named-parameters.md#named-parameters).
* You can [pad with zeros to a width of 2](../../alloc/fmt/width-fill-and-alignment.md#width) with `:0>2`.
For hexadecimals, you can use `:02X`.

Bonus:

* If you would like to experiment with [type casting](../types/casting.md) in advance,
the formula for [calculating a color in the RGB color space](https://www.rapidtables.com/web/color/RGB_Color.html#rgb-format) is
`RGB = (R * 65_536) + (G * 256) + B`, where `R is RED, G is GREEN, and B is BLUE`.
An unsigned 8-bit integer (`u8`) can only hold numbers up to 255. To cast `u8` to `u32`, you can write `variable_name as u32`.

## See also:

[`std::fmt`](../../alloc/fmt/module-and-basic-usage.md)

Source: [`fmt`](https://doc.rust-lang.org/1.100.1/rust-by-example/hello/print/fmt.html).
