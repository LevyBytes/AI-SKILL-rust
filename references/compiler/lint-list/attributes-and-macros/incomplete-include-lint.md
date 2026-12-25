# `incomplete_include` lint (deny by default)

The `incomplete_include` lint detects the use of the [`include!`](../../../core/macros/include-macro.md)
macro with a file that contains more than one expression.

## Example

```rust,ignore (needs separate file)
fn main() {
    include!("foo.txt");
}
```

where the file `foo.txt` contains:

```text
println!("hi!");
```

produces:

```text
error: include macro expected single expression in source
 --> foo.txt:1:14
  |
1 | println!("1");
  |              ^
  |
  = note: `#[deny(incomplete_include)]` on by default
```

## Explanation

The [`include!`](../../../core/macros/include-macro.md) macro is currently only intended to be used to
include a single [expression](../../../language/statements-and-expressions/expressions/expressions.md) or multiple [items](../../../language/items/items.md). Historically it
would ignore any contents after the first expression, but that can be
confusing. In the example above, the `println!` expression ends just
before the semicolon, making the semicolon "extra" information that is
ignored. Perhaps even more surprising, if the included file had
multiple print statements, the subsequent ones would be ignored!

One workaround is to place the contents in braces to create a [block
expression](../../../language/statements-and-expressions/expressions/block-expressions/block-evaluation-and-value.md). Also consider alternatives, like using functions to
encapsulate the expressions, or use [proc-macros](../../../language/macros/procedural-macros.md).

This is a lint instead of a hard error because existing projects were
found to hit this error. To be cautious, it is a lint for now. The
future semantics of the `include!` macro are also uncertain, see
[issue #35560](https://github.com/rust-lang/rust/issues/35560).

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#incomplete-include).
