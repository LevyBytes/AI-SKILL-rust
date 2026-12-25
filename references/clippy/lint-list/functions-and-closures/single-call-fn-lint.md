# `clippy::single_call_fn` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.72.0.

Message: checks for functions that are only used once

## What it does

Checks for functions that are only used once. Does not lint tests.

## Why restrict this?

If a function is only used once (perhaps because it used to be used more widely),
then the code could be simplified by moving that function's code into its caller.

However, there are reasons not to do this everywhere:

* Splitting a large function into multiple parts often improves readability
  by giving names to its parts.
* A function’s signature might serve a necessary purpose, such as constraining
  the type of a closure passed to it.
* Generic functions might call non-generic functions to reduce duplication
  in the produced machine code.

If this lint is used, prepare to `#[allow]` it a lot.

## Example

```rust,no_run
pub fn a<T>(t: &T)
where
    T: AsRef<str>,
{
    a_inner(t.as_ref())
}

fn a_inner(t: &str) {
    /* snip */
}

```

Use instead:

```rust,no_run
pub fn a<T>(t: &T)
where
    T: AsRef<str>,
{
    let t = t.as_ref();
    /* snip */
}

```

## Configuration

- [`avoid-breaking-exported-api`](../../configuration/lint-configuration/public-api-and-item-scope-options.md#avoid-breaking-exported-api) (default: `true`)

Source: [`single_call_fn.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/single_call_fn.rs#L11).
