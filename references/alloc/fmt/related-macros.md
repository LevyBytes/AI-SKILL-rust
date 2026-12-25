# `std::fmt`: `write!`, `print!`, `eprint!` and `format_args!`

## Related macros

There are a number of related macros in the [`format!`](../format-macro.md) family. The ones that
are currently implemented are:

```rust,ignore
format!      // described above
write!       // first argument is either a &mut io::Write or a &mut fmt::Write, the destination
writeln!     // same as write but appends a newline
print!       // the format string is printed to the standard output
println!     // same as print but appends a newline
eprint!      // the format string is printed to the standard error
eprintln!    // same as eprint but appends a newline
format_args! // described below.
```

#### `write!`

[`write!`](../../core/macros/write-macro.md) and [`writeln!`](../../core/macros/writeln-macro.md) are two macros which are used to emit the format string
to a specified stream. This is used to prevent intermediate allocations of
format strings and instead directly write the output. Under the hood, this
function is actually invoking the [`write_fmt`](../../core/io/write-trait/write-fmt.md) function defined on the
[`std::io::Write`](../../core/io/write-trait/write-trait.md) and the [`std::fmt::Write`](../../core/fmt/write-trait/write-trait.md) trait. Example usage is:

```rust
# #![allow(unused_must_use)]
use std::io::Write;
let mut w = Vec::new();
write!(&mut w, "Hello {}!", "world");
```

#### `print!`

This and [`println!`](../../std/macros/println-macro.md) emit their output to stdout. Similarly to the [`write!`](../../core/macros/write-macro.md)
macro, the goal of these macros is to avoid intermediate allocations when
printing output. Example usage is:

```rust
print!("Hello {}!", "world");
println!("I have a newline {}", "character at the end");
```

#### `eprint!`

The [`eprint!`](../../std/macros/eprint-and-eprintln.md) and [`eprintln!`](../../std/macros/eprint-and-eprintln.md) macros are identical to
[`print!`](../../std/macros/print-macro.md) and [`println!`](../../std/macros/println-macro.md), respectively, except they emit their
output to stderr.

#### `format_args!`

[`format_args!`](../../core/macros/format-args-and-const-format-args.md) is a curious macro used to safely pass around
an opaque object describing the format string. This object
does not require any heap allocations to create, and it only
references information on the stack. Under the hood, all of
the related macros are implemented in terms of this. First
off, some example usage is:

```rust
# #![allow(unused_must_use)]
use std::fmt;
use std::io::{self, Write};

let mut some_writer = io::stdout();
write!(&mut some_writer, "{}", format_args!("print with a {}", "macro"));

fn my_fmt_fn(args: fmt::Arguments<'_>) {
    write!(&mut io::stdout(), "{args}");
}
my_fmt_fn(format_args!(", or a {} too", "function"));
```

The result of the [`format_args!`](../../core/macros/format-args-and-const-format-args.md) macro is a value of type [`fmt::Arguments`](../../core/fmt/arguments-struct/arguments-struct.md).
This structure can then be passed to the [`write`](../../core/fmt/write-function.md) and [`format`](format-function.md) functions
inside this module in order to process the format string.
The goal of this macro is to even further prevent intermediate allocations
when dealing with formatting strings.

For example, a logging library could use the standard formatting syntax, but
it would internally pass around this structure until it has been determined
where output should go to.

Source: [`fmt.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/fmt.rs).
