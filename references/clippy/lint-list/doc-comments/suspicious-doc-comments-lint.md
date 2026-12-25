# `clippy::suspicious_doc_comments` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.70.0.

Message: suspicious usage of (outer) doc comments

## What it does

Detects the use of outer doc comments (`///`, `/**`) followed by a bang (`!`): `///!`

## Why is this bad?

Triple-slash comments (known as "outer doc comments") apply to items that follow it.
An outer doc comment followed by a bang (i.e. `///!`) has no specific meaning.

The user most likely meant to write an inner doc comment (`//!`, `/*!`), which
applies to the parent item (i.e. the item that the comment is contained in,
usually a module or crate).

## Known problems

Inner doc comments can only appear before items, so there are certain cases where the suggestion
made by this lint is not valid code. For example:

```rust
fn foo() {}
///!
fn bar() {}
```

This lint detects the doc comment and suggests changing it to `//!`, but an inner doc comment
is not valid at that position.

## Example

In this example, the doc comment is attached to the *function*, rather than the *module*.

```rust,no_run
pub mod util {
    ///! This module contains utility functions.

    pub fn dummy() {}
}
```

Use instead:

```rust,no_run
pub mod util {
    //! This module contains utility functions.

    pub fn dummy() {}
}
```

Source: [`doc/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/doc/mod.rs#L560).
