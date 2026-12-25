# `deprecated` lint (warn by default)

The `deprecated` lint detects use of deprecated items.

## Example

```rust
#[deprecated]
fn foo() {}

fn bar() {
    foo();
}
```

This will produce:

```text
warning: use of deprecated function `main::foo`
 --> lint_example.rs:6:5
  |
6 |     foo();
  |     ^^^
  |
  = note: `#[warn(deprecated)]` on by default
```

## Explanation

Items may be marked "deprecated" with the [`deprecated` attribute](../../../language/attributes/diagnostics/the-deprecated-attribute.md#the-deprecated-attribute) to
indicate that they should no longer be used. Usually the attribute
should include a note on what to use instead, or check the
documentation.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#deprecated).
