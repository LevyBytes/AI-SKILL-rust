# `clippy::too_long_first_doc_paragraph` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.82.0.

Message: ensure the first documentation paragraph is short

## What it does

Checks if the first paragraph in the documentation of items listed in the module page is too long.

## Why is this bad?

Documentation will show the first paragraph of the docstring in the summary page of a
module. Having a nice, short summary in the first paragraph is part of writing good docs.

## Example

```rust,no_run
/// A very short summary.
/// A much longer explanation that goes into a lot more detail about
/// how the thing works, possibly with doclinks and so one,
/// and probably spanning a many rows.
struct Foo {}
```

Use instead:

```rust,no_run
/// A very short summary.
///
/// A much longer explanation that goes into a lot more detail about
/// how the thing works, possibly with doclinks and so one,
/// and probably spanning a many rows.
struct Foo {}
```

Source: [`doc/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/doc/mod.rs#L640).
