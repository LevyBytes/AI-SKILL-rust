# `unused_labels` lint (warn by default)

The `unused_labels` lint detects [labels](../../../language/statements-and-expressions/expressions/loop-expressions/loop-labels.md#loop-labels) that are never used.

## Example

```rust,no_run
'unused_label: loop {}
```

This will produce:

```text
warning: unused label
 --> lint_example.rs:2:1
  |
2 | 'unused_label: loop {}
  | ^^^^^^^^^^^^^
  |
  = note: `#[warn(unused_labels)]` (part of `#[warn(unused)]`) on by default
```

## Explanation

Unused labels may signal a mistake or unfinished code. To silence the
warning for the individual label, prefix it with an underscore such as
`'_my_label:`.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#unused-labels).
