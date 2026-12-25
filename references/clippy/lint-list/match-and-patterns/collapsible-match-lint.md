# `clippy::collapsible_match` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.50.0.

Message: Nested `match` or `if let` expressions where the patterns may be "collapsed" together.

## What it does

Finds nested `match` or `if let` expressions where the patterns may be "collapsed" together
without adding any branches.

Note that this lint is not intended to find _all_ cases where nested match patterns can be merged, but only
cases where merging would most likely make the code more readable.

## Why is this bad?

It is unnecessarily verbose and complex.

## Example

```rust,no_run
fn func(opt: Option<Result<u64, String>>) {
    let n = match opt {
        Some(n) => match n {
            Ok(n) => n,
            _ => return,
        }
        None => return,
    };
}
```

Use instead:

```rust,no_run
fn func(opt: Option<Result<u64, String>>) {
    let n = match opt {
        Some(Ok(n)) => n,
        _ => return,
    };
}
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`matches/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/matches/mod.rs#L38).
