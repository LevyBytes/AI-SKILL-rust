# Active and inert attributes, and tool attributes such as `rustfmt::skip`

## Active and inert attributes

r[attributes.activity]

r[attributes.activity.intro]
An attribute is either active or inert. During attribute processing, *active attributes* remove themselves from the form they are on while *inert attributes* stay on.

The [`cfg`](../conditional-compilation/the-cfg-attribute.md) and [`cfg_attr`](../conditional-compilation/the-cfg-attr-attribute.md#the-cfg_attr-attribute) attributes are active. [Attribute macros](../macros/an-attribute-macro-and-what-it-does.md) are active. All other attributes are inert.

## Tool attributes

r[attributes.tool]

r[attributes.tool.intro]
The compiler may allow attributes for external tools where each tool resides in its own module in the [tool prelude](../names/preludes/language-macro-use-and-tool-preludes.md#tool-prelude). The first segment of the attribute path is the name of the tool, with one or more additional segments whose interpretation is up to the tool.

r[attributes.tool.ignored]
When a tool is not in use, the tool's attributes are accepted without a warning. When the tool is in use, the tool is responsible for processing and interpretation of its attributes.

r[attributes.tool.prelude]
Tool attributes are not available if the [`no_implicit_prelude`](../names/preludes/the-no-implicit-prelude-attribute.md#the-no_implicit_prelude-attribute) attribute is used.

```rust
// Tells the rustfmt tool to not format the following element.
#[rustfmt::skip]
struct S {
}

// Controls the "cyclomatic complexity" threshold for the clippy tool.
#[clippy::cyclomatic_complexity = "100"]
pub fn f() {}
```

> [!NOTE]
> `rustc` currently recognizes the tools "clippy", "rustfmt", "diagnostic", "miri", and "rust_analyzer".

Source: [`attributes`](https://doc.rust-lang.org/1.100.1/reference/attributes.html#active-and-inert-attributes).
