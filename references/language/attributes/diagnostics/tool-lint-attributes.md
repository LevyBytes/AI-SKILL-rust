# Tool lint attributes such as `clippy::` lints

r[attributes.diagnostics.lint.tool]

r[attributes.diagnostics.lint.tool.intro]
Tool lints allows using scoped lints, to `allow`, `warn`, `deny` or `forbid`
lints of certain tools.

r[attributes.diagnostics.lint.tool.activation]
Tool lints only get checked when the associated tool is active. If a lint
attribute, such as `allow`, references a nonexistent tool lint, the compiler
will not warn about the nonexistent lint until you use the tool.

Otherwise, they work just like regular lint attributes:

```rust
// set the entire `pedantic` clippy lint group to warn
#![warn(clippy::pedantic)]
// silence warnings from the `filter_map` clippy lint
#![allow(clippy::filter_map)]

fn main() {
    // ...
}

// silence the `cmp_nan` clippy lint just for this function
#[allow(clippy::cmp_nan)]
fn foo() {
    // ...
}
```

> [!NOTE]
> `rustc` currently recognizes the tool lints for "[clippy](https://github.com/rust-lang/rust-clippy)" and "[rustdoc](../../../rustdoc/rustdoc-specific-lints/setting-rustdoc-lint-levels.md)".

Source: [`diagnostics`](https://doc.rust-lang.org/1.100.1/reference/attributes/diagnostics.html#tool-lint-attributes).
