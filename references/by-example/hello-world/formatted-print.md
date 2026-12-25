# Formatted print with `format!`, `print!`, `eprintln!` and their arguments

Printing is handled by a series of [`macros`](../macro-rules/macro-rules.md) defined in
[`std::fmt`](../../alloc/fmt/module-and-basic-usage.md) some of which are:

* `format!`: write formatted text to [`String`](../std-library-types/strings.md)
* `print!`: same as `format!` but the text is printed to the console
  (io::stdout).
* `println!`: same as `print!` but a newline is appended.
* `eprint!`: same as `print!` but the text is printed to the standard error
  (io::stderr).
* `eprintln!`: same as `eprint!` but a newline is appended.

All parse text in the same fashion. As a plus, Rust checks formatting
correctness at compile time.

The full example is in [formatted-print-example.rs](../../../assets/by-example/formatted-print-example.rs), 57 lines. It is marked `editable,ignore,mdbook-runnable` upstream.

[`std::fmt`](../../alloc/fmt/module-and-basic-usage.md) contains many [`traits`](../../alloc/fmt/formatting-traits.md#formatting-traits) which govern the display
of text. The base form of two important ones are listed below:

* `fmt::Debug`: Uses the `{:?}` marker. Format text for debugging purposes.
* `fmt::Display`: Uses the `{}` marker. Format text in a more elegant, user
  friendly fashion.

Here, we used `fmt::Display` because the std library provides implementations
for these types. To print text for custom types, more steps are required.

Implementing the `fmt::Display` trait automatically implements the
[`ToString`](../../alloc/string/to-string-trait.md) trait which allows us to [convert](../conversion/to-and-from-strings.md) the type to [`String`](../std-library-types/strings.md).

In *line 43*, `#[allow(dead_code)]` is an [attribute](../attributes/attributes.md) which only applies to the item after it.

## Activities

* Fix the issue in the above code (see FIXME) so that it runs without
  error.
* Try uncommenting the line that attempts to format the `Structure` struct
  (see TODO)
* Add a `println!` macro call that prints: `Pi is roughly 3.142` by controlling
  the number of decimal places shown. For the purposes of this exercise, use
  `let pi = 3.141592` as an estimate for pi. (Hint: you may need to check the
  [`std::fmt`](../../alloc/fmt/module-and-basic-usage.md) documentation for setting the number of decimals to display)

## See also:

[`std::fmt`](../../alloc/fmt/module-and-basic-usage.md), [`macros`](../macro-rules/macro-rules.md), [`struct`](../custom-types/structures.md), [`traits`](../../alloc/fmt/formatting-traits.md#formatting-traits), and [`dead_code`](../attributes/dead-code.md)

Source: [`print`](https://doc.rust-lang.org/1.100.1/rust-by-example/hello/print.html).
