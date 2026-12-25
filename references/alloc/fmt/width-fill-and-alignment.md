# `std::fmt`: formatting parameters after the colon, width, fill and alignment

## Formatting Parameters

Each argument being formatted can be transformed by a number of formatting
parameters (corresponding to `format_spec` in [the syntax](format-string-grammar.md#syntax)). These
parameters affect the string representation of what's being formatted.

The colon `:` in format syntax divides identifier of the input data and
the formatting options, the colon itself does not change anything, only
introduces the options.

```rust
let a = 5;
let b = &a;
println!("{a:e} {b:p}"); // => 5e0 0x7ffe37b7273c
```

## Width

```rust
// All of these print "Hello x    !"
println!("Hello {:5}!", "x");
println!("Hello {:1$}!", "x", 5);
println!("Hello {1:0$}!", 5, "x");
println!("Hello {:width$}!", "x", width = 5);
let width = 5;
println!("Hello {:width$}!", "x");
```

This is a parameter for the "minimum width" that the format should take up.
If the value's string does not fill up this many characters, then the
padding specified by fill/alignment will be used to take up the required
space (see below).

The width can also be provided dynamically by referencing another argument
with a `$` suffix. Use `{:N$}` to reference the Nth positional argument
(where N is an integer), or `{:name$}` to reference a named argument. The
referenced argument must be of type [`usize`](../../core/primitive-types/integer-types/unsigned-types.md).

Referring to an argument with the dollar syntax does not affect the "next
argument" counter, so it's usually a good idea to refer to arguments by
position, or use named arguments.

## Fill/Alignment

```rust
assert_eq!(format!("Hello {:<5}!", "x"),  "Hello x    !");
assert_eq!(format!("Hello {:-<5}!", "x"), "Hello x----!");
assert_eq!(format!("Hello {:^5}!", "x"),  "Hello   x  !");
assert_eq!(format!("Hello {:>5}!", "x"),  "Hello     x!");
```

The optional fill character and alignment is provided normally in conjunction with the
[`width`](#width) parameter. It must be defined before `width`, right after the `:`.
This indicates that if the value being formatted is smaller than
`width` some extra characters will be printed around it.
Filling comes in the following variants for different alignments:

* `[fill]<` - the argument is left-aligned in `width` columns
* `[fill]^` - the argument is center-aligned in `width` columns
* `[fill]>` - the argument is right-aligned in `width` columns

The default [fill/alignment](#fillalignment) for non-numerics is a space and
left-aligned. The
default for numeric formatters is also a space character but with right-alignment. If
the `0` flag (see below) is specified for numerics, then the implicit fill character is
`0`.

Note that alignment might not be implemented by some types. In particular, it
is not generally implemented for the `Debug` trait.  A good way to ensure
padding is applied is to format your input, then pad this resulting string
to obtain your output:

```rust
println!("Hello {:^15}!", format!("{:?}", Some("hi"))); // => "Hello   Some("hi")   !"
```

Source: [`fmt.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/fmt.rs).
