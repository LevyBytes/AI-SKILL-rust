# `clippy::redundant_static_lifetimes` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.37.0.

Message: Using explicit `'static` lifetime for constants or statics when elision rules would allow omitting them.

## What it does

Checks for constants and statics with an explicit `'static` lifetime.

## Why is this bad?

Adding `'static` to every reference can create very
complicated types.

## Example

```rust,ignore
const FOO: &'static [(&'static str, &'static str, fn(&Bar) -> bool)] =
&[...]
static FOO: &'static [(&'static str, &'static str, fn(&Bar) -> bool)] =
&[...]
```

This code can be rewritten as

```rust,ignore
 const FOO: &[(&str, &str, fn(&Bar) -> bool)] = &[...]
 static FOO: &[(&str, &str, fn(&Bar) -> bool)] = &[...]
```

## Past names

- `clippy::const_static_lifetime`

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`redundant_static_lifetimes.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/redundant_static_lifetimes.rs#L10).
