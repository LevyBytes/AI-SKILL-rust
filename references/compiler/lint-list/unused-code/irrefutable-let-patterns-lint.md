# `irrefutable_let_patterns` lint (warn by default)

The `irrefutable_let_patterns` lint detects [irrefutable patterns](../../../language/patterns/refutability.md#refutability)
in [`if let`](../../../language/statements-and-expressions/expressions/if-expressions/if-conditions-and-branches.md)s, [`while let`](../../../language/statements-and-expressions/expressions/loop-expressions/loops-and-infinite-loops.md)s, and `if let` guards.

## Example

```rust
if let _ = 123 {
    println!("always runs!");
}
```

This will produce:

```text
warning: irrefutable `if let` pattern
 --> lint_example.rs:2:4
  |
2 | if let _ = 123 {
  |    ^^^^^^^^^^^
  |
  = note: this pattern will always match, so the `if let` is useless
  = help: consider replacing the `if let` with a `let`
  = note: `#[warn(irrefutable_let_patterns)]` on by default
```

## Explanation

There usually isn't a reason to have an irrefutable pattern in an
`if let` or `while let` statement, because the pattern will always match
successfully. A [`let`](../../../language/statements-and-expressions/statements/item-and-let-declaration-statements.md#let-statements) or [`loop`](../../../language/statements-and-expressions/expressions/loop-expressions/loops-and-infinite-loops.md#infinite-loops) statement will suffice. However,
when generating code with a macro, forbidding irrefutable patterns
would require awkward workarounds in situations where the macro
doesn't know if the pattern is refutable or not. This lint allows
macros to accept this form, while alerting for a possibly incorrect
use in normal code.

See [RFC 2086](https://rust-lang.github.io/rfcs/2086-allow-if-let-irrefutables.html) for more details.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#irrefutable-let-patterns).
