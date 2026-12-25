# `clippy::needless_continue` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: `continue` statements that can be replaced by a rearrangement of code

## What it does

The lint checks for `if`-statements appearing in loops
that contain a `continue` statement in either their main blocks or their
`else`-blocks, when omitting the `else`-block possibly with some
rearrangement of code can make the code easier to understand.
The lint also checks if the last statement in the loop is a `continue`

## Why is this bad?

Having explicit `else` blocks for `if` statements
containing `continue` in their THEN branch adds unnecessary branching and
nesting to the code. Having an else block containing just `continue` can
also be better written by grouping the statements following the whole `if`
statement within the THEN block and omitting the else block completely.

## Example

```rust,no_run
# fn condition() -> bool { false }
# fn update_condition() {}
# let x = false;
while condition() {
    update_condition();
    if x {
        // ...
    } else {
        continue;
    }
    println!("Hello, world");
}
```

Could be rewritten as

```rust,no_run
# fn condition() -> bool { false }
# fn update_condition() {}
# let x = false;
while condition() {
    update_condition();
    if x {
        // ...
        println!("Hello, world");
    }
}
```

Source: [`needless_continue.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/needless_continue.rs#L10).
