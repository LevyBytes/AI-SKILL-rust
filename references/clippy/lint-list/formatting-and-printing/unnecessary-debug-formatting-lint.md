# `clippy::unnecessary_debug_formatting` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.87.0.

Message: `Debug` formatting applied to an `OsStr` or `Path` when `.display()` is available

## What it does

Checks for `Debug` formatting (`{:?}`) applied to an `OsStr` or `Path`.

This includes:

- Format specifiers on `format_args!()` (width, precision have no effect)
- Format width too small for the format trait (e.g. `{:#02x}` outputs "0x1"
  so width 2 has no effect; minimum is 4 for alternate hex/octal/binary)

## Why is this bad?

Rust doesn't guarantee what `Debug` formatting looks like, and it could
change in the future. `OsStr`s and `Path`s can be `Display` formatted
using their `display` methods.

Furthermore, with `Debug` formatting, certain characters are escaped.
Thus, a `Debug` formatted `Path` is less likely to be clickable.

## Example

```rust,no_run
# use std::path::Path;
let path = Path::new("...");
println!("The path is {:?}", path);
```

Use instead:

```rust,no_run
# use std::path::Path;
let path = Path::new("…");
println!("The path is {}", path.display());
```

Source: [`format_args.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/format_args.rs#L172).
