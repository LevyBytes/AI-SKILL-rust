# `clippy::print_in_format_impl` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.61.0.

Message: use of a print macro in a formatting trait impl

## What it does

Checks for usage of `println`, `print`, `eprintln` or `eprint` in an
implementation of a formatting trait.

## Why is this bad?

Using a print macro is likely unintentional since formatting traits
should write to the `Formatter`, not stdout/stderr.

## Example

```rust,no_run
use std::fmt::{Display, Error, Formatter};

struct S;
impl Display for S {
    fn fmt(&self, f: &mut Formatter) -> Result<(), Error> {
        println!("S");

        Ok(())
    }
}
```

Use instead:

```rust,no_run
use std::fmt::{Display, Error, Formatter};

struct S;
impl Display for S {
    fn fmt(&self, f: &mut Formatter) -> Result<(), Error> {
        writeln!(f, "S");

        Ok(())
    }
}
```

Source: [`format_impl.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/format_impl.rs#L12).
