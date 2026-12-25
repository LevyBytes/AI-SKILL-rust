# About the Reference: its scope, Rust releases and contributing

## Introduction

This book is the primary reference for the Rust programming language.

> [!NOTE]
> For known bugs and omissions in this book, see our [GitHub issues](https://github.com/rust-lang/reference/issues). If you see a case where the compiler behavior and the text here do not agree, file an issue so we can think about which is correct.

## Rust releases

Rust has a new language release every six weeks.
The first stable release of the language was Rust 1.0.0, followed by Rust 1.1.0 and so on.
Tools (`rustc`, `cargo`, etc.) and documentation ([Standard library](../std/std-crate-and-what-its-documentation-contains.md), this book, etc.) are released with the language release.

The latest release of this book, matching the latest Rust version, can always be found at <https://doc.rust-lang.org/reference/>.
Prior versions can be found by adding the Rust version before the "reference" directory.
For example, the Reference for Rust 1.49.0 is located at <https://doc.rust-lang.org/1.49.0/reference/>.

## What *The Reference* is not

This book does not serve as an introduction to the language.
Background familiarity with the language is assumed.
A separate [book](../book/the-rust-programming-language.md) is available to help acquire such background familiarity.

This book also does not serve as a reference to the [standard library](../std/std-crate-and-what-its-documentation-contains.md) included in the language distribution.
Those libraries are documented separately by extracting documentation attributes from their source code.
Many of the features that one might expect to be language features are library features in Rust, so what you're looking for may be there, not here.

Similarly, this book does not usually document the specifics of `rustc` as a tool or of Cargo.
`rustc` has its own [book](../compiler/what-is-rustc.md).
Cargo has a [book](../cargo/the-cargo-book.md) that contains a [reference](../cargo/cargo-reference/INDEX.md).
There are a few pages such as [linkage](crate-types-and-linkage.md) that still describe how `rustc` works.

This book also only serves as a reference to what is available in stable Rust.
For unstable features being worked on, see the [Unstable Book](../unstable-features/the-unstable-book.md).

Rust compilers, including `rustc`, will perform optimizations.
The reference does not specify what optimizations are allowed or disallowed.
Instead, think of the compiled program as a black box.
You can only probe by running it, feeding it input and observing its output.
Everything that happens that way must conform to what the reference says.

## Contributing

We welcome contributions of all kinds.

You can contribute to this book by opening an issue or sending a pull request to [the Rust Reference repository](https://github.com/rust-lang/reference/).
If this book does not answer your question, and you think its answer is in scope of it, please do not hesitate to [file an issue](https://github.com/rust-lang/reference/issues) or ask about it in the `t-lang/doc` stream on [Zulip](https://rust-lang.zulipchat.com/#narrow/stream/237824-t-lang.2Fdoc).
Knowing what people use this book for the most helps direct our attention to making those sections the best that they can be.
And of course, if you see anything that is wrong or is non-normative but not specifically called out as such, please also [file an issue](https://github.com/rust-lang/reference/issues).

Source: [`introduction`](https://doc.rust-lang.org/1.100.1/reference/introduction.html).
