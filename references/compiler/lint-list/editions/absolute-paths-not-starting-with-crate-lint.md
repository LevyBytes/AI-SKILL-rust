# `absolute_paths_not_starting_with_crate` lint (allowed by default)

The `absolute_paths_not_starting_with_crate` lint detects fully
qualified paths that start with a module name instead of `crate`,
`self`, or an extern crate name

## Example

```rust,edition2015,compile_fail
#![deny(absolute_paths_not_starting_with_crate)]

mod foo {
    pub fn bar() {}
}

fn main() {
    ::foo::bar();
}
```

This will produce:

```text
error: absolute paths must start with `self`, `super`, `crate`, or an external crate name in the 2018 edition
 --> lint_example.rs:8:5
  |
8 |     ::foo::bar();
  |     ^^^^^^^^^^ help: use `crate`: `crate::foo::bar`
  |
  = warning: this is accepted in the current edition (Rust 2015) but is a hard error in Rust 2018!
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2018/path-changes.html>
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(absolute_paths_not_starting_with_crate)]
  |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

## Explanation

Rust [editions](../../../editions/about-the-edition-guide.md) allow the language to evolve without breaking
backwards compatibility. This lint catches code that uses absolute
paths in the style of the 2015 edition. In the 2015 edition, absolute
paths (those starting with `::`) refer to either the crate root or an
external crate. In the 2018 edition it was changed so that they only
refer to external crates. The path prefix `crate::` should be used
instead to reference items from the crate root.

If you switch the compiler from the 2015 to 2018 edition without
updating the code, then it will fail to compile if the old style paths
are used. You can manually change the paths to use the `crate::`
prefix to transition to the 2018 edition.

This lint solves the problem automatically. It is "allow" by default
because the code is perfectly valid in the 2015 edition. The [`cargo fix`](../../../cargo/cargo-commands/build-commands/cargo-fix/cargo-fix-description.md) tool with the `--edition` flag will switch this lint to "warn"
and automatically apply the suggested fix from the compiler. This
provides a completely automated way to update old code to the 2018
edition.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#absolute-paths-not-starting-with-crate).
