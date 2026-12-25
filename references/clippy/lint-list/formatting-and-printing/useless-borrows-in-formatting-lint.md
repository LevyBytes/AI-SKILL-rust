# `clippy::useless_borrows_in_formatting` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.97.0.

Message: redundant reference in format args causes double reference

## What it does

Detects format!-style macros (e.g. `format!`, `println!`, `write!`) where an argument
is passed with an explicit `&` but the value is already a reference, resulting in a
double reference (e.g. `&&T`).

## Why is this bad?

The extra `&` is redundant and can make the code less clear. Format macros take
references to the arguments internally, so passing `&x` when `x` is already a
reference produces a double reference. The compiler is currently unable to
optimize double references, which results in about 6% degradation per call.

## Example

```rust,no_run
let s: &str = "hello";
println!("{}", &s);
```

Use instead:

```rust,no_run
let s: &str = "hello";
println!("{}", s);
```

Source: [`format_args.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/format_args.rs#L277).
