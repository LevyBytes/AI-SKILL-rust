# `clippy::pointer_format` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.89.0.

Message: formatting a pointer

## What it does

Detects [pointer format](../../../alloc/fmt/formatting-traits.md#formatting-traits) as well as `Debug` formatting of raw pointers or function pointers
or any types that have a derived `Debug` impl that recursively contains them.

## Why restrict this?

The addresses are only useful in very specific contexts, and certain projects may want to keep addresses of
certain data structures or functions from prying hacker eyes as an additional line of security.

## Known problems

The lint currently only looks through derived `Debug` implementations. Checking whether a manual
implementation prints an address is left as an exercise to the next lint implementer.

## Example

```rust,no_run
let foo = &0_u32;
fn bar() {}
println!("{:p}", foo);
let _ = format!("{:?}", &(bar as fn()));
```

Source: [`format_args.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/format_args.rs#L61).
