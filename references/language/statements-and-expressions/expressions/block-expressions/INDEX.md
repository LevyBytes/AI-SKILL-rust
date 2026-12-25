# Block expressions

- Open when the value of `{ ... }` is unexpected, or its local items and drop order matter. [Block expressions: evaluation, value and labeled blocks](block-evaluation-and-value.md).
- Open when a block that returns or panics still gets a type, or a block is used where a place is expected. [Diverging blocks and block value contexts](diverging-blocks-and-block-value-contexts.md).
- Open when creating a future inline, with captures by reference or `move`, and `?` or `return` inside it. [`async` blocks](async-blocks.md).
- Open when an expression inside a function must be computed at compile time, or fail the build. [`const` blocks](const-blocks.md).
- Open when wrapping an operation such as a raw pointer read in an expression. [`unsafe` blocks](unsafe-blocks.md).
- Open when putting `#[cfg]` or a lint attribute on or inside a block. [Attributes on block expressions](attributes-on-block-expressions.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
