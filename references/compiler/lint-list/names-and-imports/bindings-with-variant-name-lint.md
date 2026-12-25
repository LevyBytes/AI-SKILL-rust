# `bindings_with_variant_name` lint (deny by default)

The `bindings_with_variant_name` lint detects pattern bindings with
the same name as one of the matched variants.

## Example

```rust,compile_fail
pub enum Enum {
    Foo,
    Bar,
}

pub fn foo(x: Enum) {
    match x {
        Foo => {}
        Bar => {}
    }
}
```

This will produce:

```text
error[E0170]: pattern binding `Foo` is named the same as one of the variants of the type `main::Enum`
 --> lint_example.rs:9:9
  |
9 |         Foo => {}
  |         ^^^ help: to match on the variant, qualify the path: `main::Enum::Foo`
  |
  = note: `#[deny(bindings_with_variant_name)]` on by default
```

## Explanation

It is usually a mistake to specify an enum variant name as an
[identifier pattern](../../../language/patterns/identifier-pattern-bindings-and-subpatterns.md). In the example above, the `match` arms are
specifying a variable name to bind the value of `x` to. The second arm
is ignored because the first one matches *all* values. The likely
intent is that the arm was intended to match on the enum variant.

Two possible solutions are:

* Specify the enum variant using a [path pattern](../../../language/patterns/path-patterns.md), such as
  `Enum::Foo`.
* Bring the enum variants into local scope, such as adding `use Enum::*;` to the beginning of the `foo` function in the example
  above.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#bindings-with-variant-name).
