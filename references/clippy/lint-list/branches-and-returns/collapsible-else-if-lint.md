# `clippy::collapsible_else_if` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.51.0.

Message: nested `else`-`if` expressions that can be collapsed (e.g., `else { if x { ... } }`)

## What it does

Checks for collapsible `else { if ... }` expressions
that can be collapsed to `else if ...`.

## Why is this bad?

Each `if`-statement adds one level of nesting, which
makes code look more complex than it really is.

## Example

```rust,ignore

if x {
    …
} else {
    if y {
        …
    }
}
```

Should be written:

```rust,ignore
if x {
    …
} else if y {
    …
}
```

## Configuration

- [`lint-commented-code`](../../configuration/lint-configuration/code-style/block-comment-and-semicolon-options.md#lint-commented-code): Whether collapsible `if` and `else if` chains are linted if they contain comments inside the parts that would be collapsed. (default: `false`)

Source: [`collapsible_if.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/collapsible_if.rs#L13).
