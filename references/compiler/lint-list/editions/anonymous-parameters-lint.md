# `anonymous_parameters` lint (warn by default)

The `anonymous_parameters` lint detects anonymous parameters in trait
definitions.

## Example

```rust,edition2015,compile_fail
#![deny(anonymous_parameters)]
// edition 2015
pub trait Foo {
    fn foo(usize);
}
fn main() {}
```

This will produce:

```text
error: anonymous parameters are deprecated and will be removed in the next edition
 --> lint_example.rs:4:12
  |
4 |     fn foo(usize);
  |            ^^^^^ help: try naming the parameter or explicitly ignoring it: `_: usize`
  |
  = warning: this is accepted in the current edition (Rust 2015) but is a hard error in Rust 2018!
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2018/trait-fn-parameters.html>
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(anonymous_parameters)]
  |         ^^^^^^^^^^^^^^^^^^^^
```

## Explanation

This syntax is mostly a historical accident, and can be worked around
quite easily by adding an `_` pattern or a descriptive identifier:

```rust
trait Foo {
    fn foo(_: usize);
}
```

This syntax is now a hard error in the 2018 edition. In the 2015
edition, this lint is "warn" by default. This lint
enables the [`cargo fix`](../../../cargo/cargo-commands/build-commands/cargo-fix/cargo-fix-description.md) tool with the `--edition` flag to
automatically transition old code from the 2015 edition to 2018. The
tool will run this lint and automatically apply the
suggested fix from the compiler (which is to add `_` to each
parameter). This provides a completely automated way to update old
code for a new edition. See [issue #41686](https://github.com/rust-lang/rust/issues/41686) for more details.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#anonymous-parameters).
