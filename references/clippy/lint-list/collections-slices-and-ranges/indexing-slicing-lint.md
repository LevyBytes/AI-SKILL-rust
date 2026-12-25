# `clippy::indexing_slicing` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: pre 1.29.0.

Message: indexing/slicing usage

## What it does

Checks for usage of indexing or slicing that may panic at runtime.

This lint does not report on indexing or slicing operations
that always panic, [out_of_bounds_indexing](out-of-bounds-indexing-lint.md) already
handles those cases.

## Why restrict this?

To avoid implicit panics from indexing and slicing.

There are “checked” alternatives which do not panic, and can be used with `unwrap()` to make
an explicit panic when it is desired.

## Limitations

This lint does not check for the usage of indexing or slicing on strings. These are covered
by the more specific `string_slice` lint.

## Example

```rust,no_run
// Vector
let x = vec![0, 1, 2, 3];

x[2];
x[100];
&x[2..100];

// Array
let y = [0, 1, 2, 3];

let i = 10; // Could be a runtime value
let j = 20;
&y[i..j];
```

Use instead:

```rust,no_run
# let x = vec![0, 1, 2, 3];
x.get(2);
x.get(100);
x.get(2..100);

# let y = [0, 1, 2, 3];
let i = 10;
let j = 20;
y.get(i..j);
```

## Configuration

- [`allow-indexing-slicing-in-tests`](../../configuration/lint-configuration/exemptions-in-tests-and-constants/indexing-and-slicing.md#allow-indexing-slicing-in-tests): Whether `indexing_slicing` should be allowed in test functions or `#[cfg(test)]` (default: `false`)
- [`suppress-restriction-lint-in-const`](../../configuration/lint-configuration/exemptions-in-tests-and-constants/indexing-and-slicing.md#suppress-restriction-lint-in-const): Whether to suppress a restriction lint in constant code. In same cases the restructured operation might not be unavoidable, as the suggested counterparts are unavailable in constant code. This configuration will cause restriction lints to trigger even if no suggestion can be made. (default: `false`)

Source: [`indexing_slicing.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/indexing_slicing.rs#L12).
