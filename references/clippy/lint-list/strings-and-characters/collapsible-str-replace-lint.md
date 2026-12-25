# `clippy::collapsible_str_replace` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.65.0.

Message: collapse consecutive calls to str::replace (2 or more) into a single call

## What it does

Checks for consecutive calls to `str::replace` (2 or more)
that can be collapsed into a single call.

## Why is this bad?

Consecutive `str::replace` calls scan the string multiple times
with repetitive code.

## Example

```rust,no_run
let hello = "hesuo worpd"
    .replace('s', "l")
    .replace("u", "l")
    .replace('p', "l");
```

Use instead:

```rust,no_run
let hello = "hesuo worpd".replace(['s', 'u', 'p'], "l");
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L494).
