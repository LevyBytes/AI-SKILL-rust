# `clippy::semicolon_outside_block` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.68.0.

Message: add a semicolon outside the block

## What it does

Suggests moving the semicolon from a block's final expression outside of the block.

## Why restrict this?

For consistency it's best to have the semicolon inside/outside the block. Either way is fine
and this lint suggests outside the block.
Take a look at `semicolon_inside_block` for the other alternative.

## Example

```rust,no_run
# fn f(_: u32) {}
# let x = 0;
unsafe { f(x); }
```

Use instead:

```rust,no_run
# fn f(_: u32) {}
# let x = 0;
unsafe { f(x) };
```

## Configuration

- [`semicolon-outside-block-ignore-multiline`](../../configuration/lint-configuration/code-style/block-comment-and-semicolon-options.md#semicolon-outside-block-ignore-multiline): Whether to lint only if it's singleline. (default: `false`)

Source: [`semicolon_block.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/semicolon_block.rs#L39).
