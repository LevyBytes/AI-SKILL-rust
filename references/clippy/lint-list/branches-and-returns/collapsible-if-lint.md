# `clippy::collapsible_if` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: nested `if`s that can be collapsed (e.g., `if x { if y { ... } }`

## What it does

Checks for nested `if` statements which can be collapsed
by `&&`-combining their conditions.

## Why is this bad?

Each `if`-statement adds one level of nesting, which
makes code look more complex than it really is.

## Example

```rust,no_run
# let (x, y) = (true, true);
if x {
    if y {
        // …
    }
}
```

Use instead:

```rust,no_run
# let (x, y) = (true, true);
if x && y {
    // …
}
```

## Configuration

- [`lint-commented-code`](../../configuration/lint-configuration/code-style/block-comment-and-semicolon-options.md#lint-commented-code): Whether collapsible `if` and `else if` chains are linted if they contain comments inside the parts that would be collapsed. (default: `false`)

Source: [`collapsible_if.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/collapsible_if.rs#L49).
