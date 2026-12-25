# `unreachable_cfg_select_predicates` lint (warn by default)

The `unreachable_cfg_select_predicates` lint detects unreachable configuration
predicates in the `cfg_select!` macro.

## Example

```rust
cfg_select! {
    _ => (),
    windows => (),
}
```

This will produce:

```text
warning: unreachable configuration predicate
 --> lint_example.rs:4:5
  |
3 |     _ => (),
  |     - always matches
4 |     windows => (),
  |     ^^^^^^^ this configuration predicate is never reached
  |
  = note: `#[warn(unreachable_cfg_select_predicates)]` (part of `#[warn(unused)]`) on by default
```

## Explanation

This usually indicates a mistake in how the predicates are specified or
ordered. In this example, the `_` predicate will always match, so the
`windows` is impossible to reach. Remember, arms match in order, you
probably wanted to put the `windows` case above the `_` case.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#unreachable-cfg-select-predicates).
