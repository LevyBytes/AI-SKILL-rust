# `clippy::unnecessary_trailing_comma` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.95.0.

Message: unnecessary trailing comma before closing parenthesis

## What it does

Suggests removing an unnecessary trailing comma before the closing parenthesis in
single-line macro invocations.

## Why is this bad?

The trailing comma is redundant and removing it is more consistent with how
`rustfmt` formats regular function calls.

## Known limitations

This lint currently only runs on format-like macros (e.g. `format!`, `println!`,
`write!`) because it relies on format-argument parsing; applying it to arbitrary
user macros could cause incorrect suggestions. It may be extended to other
macros in the future. Only single-line macro invocations are linted.

## Example

```rust,no_run
println!("Foo={}", 1,);
```

Use instead:

```rust,no_run
println!("Foo={}", 1);
```

Source: [`format_args.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/format_args.rs#L207).
