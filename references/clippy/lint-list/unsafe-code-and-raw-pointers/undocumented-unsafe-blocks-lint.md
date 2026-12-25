# `clippy::undocumented_unsafe_blocks` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.58.0.

Message: creating an unsafe block without explaining why it is safe

## What it does

Checks for `unsafe` blocks and impls without a `// SAFETY: ` comment
explaining why the unsafe operations performed inside
the block are safe.

Note the comment must appear on the line(s) preceding the unsafe block
with nothing appearing in between. The following is ok:

```rust,ignore
foo(
    // SAFETY:
    // This is a valid safety comment
    unsafe { *x }
)
```

But neither of these are:

```rust,ignore
// SAFETY:
// This is not a valid safety comment
foo(
    /* SAFETY: Neither is this */ unsafe { *x },
);
```

## Why restrict this?

Undocumented unsafe blocks and impls can make it difficult to read and maintain code.
Writing out the safety justification may help in discovering unsoundness or bugs.

## Example

```rust,no_run
use std::ptr::NonNull;
let a = &mut 42;

let ptr = unsafe { NonNull::new_unchecked(a) };
```

Use instead:

```rust,no_run
use std::ptr::NonNull;
let a = &mut 42;

// SAFETY: references are guaranteed to be non-null.
let ptr = unsafe { NonNull::new_unchecked(a) };
```

## Configuration

- [`accept-comment-above-attributes`](../../configuration/lint-configuration/documentation-and-comments/safety-comment-placement.md#accept-comment-above-attributes): Whether to accept a safety comment to be placed above the attributes for the `unsafe` block (default: `true`)
- [`accept-comment-above-statement`](../../configuration/lint-configuration/documentation-and-comments/safety-comment-placement.md#accept-comment-above-statement): Whether to accept a safety comment to be placed above the statement containing the `unsafe` block (default: `true`)

Source: [`undocumented_unsafe_blocks.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/undocumented_unsafe_blocks.rs#L17).
