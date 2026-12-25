# `clippy::manual_option_as_slice` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.86.0.

Message: manual `Option::as_slice`

## What it does

This detects various manual reimplementations of `Option::as_slice`.

## Why is this bad?

Those implementations are both more complex than calling `as_slice`
and unlike that incur a branch, pessimizing performance and leading
to more generated code.

## Example

```rust,no_run
# let opt = Some(1);
_ = opt.as_ref().map_or(&[][..], std::slice::from_ref);
_ = match opt.as_ref() {
    Some(f) => std::slice::from_ref(f),
    None => &[],
};
```

Use instead:

```rust,no_run
# let opt = Some(1);
_ = opt.as_slice();
_ = opt.as_slice();
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`manual_option_as_slice.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/manual_option_as_slice.rs#L12).
