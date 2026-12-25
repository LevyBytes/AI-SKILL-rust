# `std::fmt`: formatting traits and implementing `Display` or `Debug`

## Formatting traits

When requesting that an argument be formatted with a particular type, you
are actually requesting that an argument ascribes to a particular trait.
This allows multiple actual types to be formatted via `{:x}` (like [`i8`](../../core/primitive-types/integer-types/signed-types.md) as
well as [`isize`](../../core/primitive-types/integer-types/signed-types.md)). The current mapping of types to traits is:

* *nothing* ⇒ [`Display`](../../core/fmt/display-trait.md)
* `?` ⇒ [`Debug`](../../core/fmt/debug-trait/debug-trait.md)
* `x?` ⇒ [`Debug`](../../core/fmt/debug-trait/debug-trait.md) with lower-case hexadecimal integers
* `X?` ⇒ [`Debug`](../../core/fmt/debug-trait/debug-trait.md) with upper-case hexadecimal integers
* `o` ⇒ [`Octal`](../../core/fmt/octal-trait.md)
* `x` ⇒ [`LowerHex`](../../core/fmt/lower-hex-trait.md)
* `X` ⇒ [`UpperHex`](../../core/fmt/upper-hex-trait.md)
* `p` ⇒ [`Pointer`](../../core/fmt/pointer-trait.md)
* `b` ⇒ [`Binary`](../../core/fmt/binary-trait.md)
* `e` ⇒ [`LowerExp`](../../core/fmt/lower-exp-trait.md)
* `E` ⇒ [`UpperExp`](../../core/fmt/upper-exp-trait.md)

What this means is that any type of argument which implements the
[`fmt::Binary`](../../core/fmt/binary-trait.md) trait can then be formatted with `{:b}`. Implementations
are provided for these traits for a number of primitive types by the
standard library as well. If no format is specified (as in `{}` or `{:6}`),
then the format trait used is the [`Display`](../../core/fmt/display-trait.md) trait.

When implementing a format trait for your own type, you will have to
implement a method of the signature:

```rust
# #![allow(dead_code)]
# use std::fmt;
# struct Foo; // our custom type
# impl fmt::Display for Foo {
fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
# write!(f, "testing, testing")
# } }
```

Your type will be passed as `self` by-reference, and then the function
should emit output into the Formatter `f` which implements `fmt::Write`. It is up to each
format trait implementation to correctly adhere to the requested formatting parameters.
The values of these parameters can be accessed with methods of the
[`Formatter`](../../core/fmt/formatter-struct/formatter-struct.md) struct. In order to help with this, the [`Formatter`](../../core/fmt/formatter-struct/formatter-struct.md) struct also
provides some helper methods.

Additionally, the return value of this function is [`fmt::Result`](../../core/fmt/result-alias.md) which is a
type alias of [`Result<(), std::fmt::Error>`](../../core/result/result-enum/result-enum.md). Formatting implementations
should ensure that they propagate errors from the [`Formatter`](../../core/fmt/formatter-struct/formatter-struct.md) (e.g., when
calling [`write!`](../../core/macros/write-macro.md)). However, they should never return errors spuriously. That
is, a formatting implementation must and may only return an error if the
passed-in [`Formatter`](../../core/fmt/formatter-struct/formatter-struct.md) returns an error. This is because, contrary to what
the function signature might suggest, string formatting is an infallible
operation. This function only returns a [`Result`](../../core/fmt/result-alias.md) because writing to the
underlying stream might fail and it must provide a way to propagate the fact
that an error has occurred back up the stack.

An example of implementing the formatting traits would look
like:

The full example is in [formatting-traits-example.rs](../../../assets/alloc/formatting-traits-example.rs), 41 lines.

#### `fmt::Display` vs `fmt::Debug`

These two formatting traits have distinct purposes:

- [`fmt::Display`](../../core/fmt/display-trait.md) implementations assert that the type can be faithfully
  represented as a UTF-8 string at all times. It is **not** expected that
  all types implement the [`Display`](../../core/fmt/display-trait.md) trait.
- [`fmt::Debug`](../../core/fmt/debug-trait/debug-trait.md) implementations should be implemented for **all** public types.
  Output will typically represent the internal state as faithfully as possible.
  The purpose of the [`Debug`](../../core/fmt/debug-trait/debug-trait.md) trait is to facilitate debugging Rust code. In
  most cases, using `#[derive(Debug)]` is sufficient and recommended.

Some examples of the output from both traits:

```rust
assert_eq!(format!("{} {:?}", 3, 4), "3 4");
assert_eq!(format!("{} {:?}", 'a', 'b'), "a 'b'");
assert_eq!(format!("{} {:?}", "foo\n", "bar\n"), "foo\n \"bar\\n\"");
```

Source: [`fmt.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/fmt.rs).
