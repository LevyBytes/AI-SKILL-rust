# `bare_trait_objects` lint (warn by default)

The `bare_trait_objects` lint suggests using `dyn Trait` for trait
objects.

## Example

```rust,edition2018
trait Trait { }

fn takes_trait_object(_: Box<Trait>) {
}
```

This will produce:

```text
warning: trait objects without an explicit `dyn` are deprecated
 --> lint_example.rs:4:30
  |
4 | fn takes_trait_object(_: Box<Trait>) {
  |                              ^^^^^
  |
  = warning: this is accepted in the current edition (Rust 2018) but is a hard error in Rust 2021!
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2021/warnings-promoted-to-error.html>
  = note: `#[warn(bare_trait_objects)]` (part of `#[warn(rust_2021_compatibility)]`) on by default
help: if this is a dyn-compatible trait, use `dyn`
  |
4 | fn takes_trait_object(_: Box<dyn Trait>) {
  |                              +++
```

## Explanation

Without the `dyn` indicator, it can be ambiguous or confusing when
reading code as to whether or not you are looking at a trait object.
The `dyn` keyword makes it explicit, and adds a symmetry to contrast
with [`impl Trait`](../../../book/generic-types-traits-and-lifetimes/traits/using-traits-as-parameters.md).

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#bare-trait-objects).
