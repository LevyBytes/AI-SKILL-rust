# `text_direction_codepoint_in_literal` lint (deny by default)

The `text_direction_codepoint_in_literal` lint detects Unicode codepoints that change the
visual representation of text on screen in a way that does not correspond to their on
memory representation.

## Explanation

The unicode characters `\u{202A}`, `\u{202B}`, `\u{202D}`, `\u{202E}`, `\u{2066}`,
`\u{2067}`, `\u{2068}`, `\u{202C}` and `\u{2069}` make the flow of text on screen change
its direction on software that supports these codepoints. This makes the text "abc" display
as "cba" on screen. By leveraging software that supports these, people can write specially
crafted literals that make the surrounding code seem like it's performing one action, when
in reality it is performing another. Because of this, we proactively lint against their
presence to avoid surprises.

## Example

```rust,compile_fail
#![deny(text_direction_codepoint_in_literal)]
fn main() {

## unconditional-panic

The `unconditional_panic` lint detects an operation that will cause a
panic at runtime.

### Example

```rust,compile_fail
# #![allow(unused)]
let x = 1 / 0;
```

This will produce:

```text
error: this operation will panic at runtime
 --> lint_example.rs:3:9
  |
3 | let x = 1 / 0;
  |         ^^^^^ attempt to divide `1_i32` by zero
  |
  = note: `#[deny(unconditional_panic)]` on by default
```

## Explanation

This lint detects code that is very likely incorrect because it will
always panic, such as division by zero and out-of-bounds array
accesses. Consider adjusting your code if this is a bug, or using the
`panic!` or `unreachable!` macro instead in case the panic is intended.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#text-direction-codepoint-in-literal).
