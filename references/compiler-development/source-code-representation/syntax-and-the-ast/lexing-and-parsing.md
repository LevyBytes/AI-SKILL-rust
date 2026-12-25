# Lexing and parsing: `rustc_lexer` and `rustc_parse`

The very first thing the compiler does is take the program (in UTF-8 Unicode text)
and turn it into a data format the compiler can work with more conveniently than strings.
This happens in two stages: Lexing and Parsing.

  1. _Lexing_ takes strings and turns them into streams of [tokens](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_ast/token/index.html).
     For example, `foo.bar + buz` would be turned into the tokens `foo`, `.`, `bar`,
  `+`, and `buz`.
  This is implemented in [`rustc_lexer`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lexer/index.html).


  2. _Parsing_ takes streams of tokens and turns them into a structured form
  which is easier for the compiler to work with, usually called an [*Abstract
  Syntax Tree* (AST)](ast-validation.md).

## The AST

The AST mirrors the structure of a Rust program in memory, using a `Span` to
link a particular AST node back to its source text.
The AST is defined in [`rustc_ast`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_ast/index.html), along with some definitions for tokens and token
streams, data structures/traits for mutating ASTs, and shared definitions for
other AST-related parts of the compiler (like the lexer and macro-expansion).

Every node in the AST has its own [`NodeId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_ast/node_id/struct.NodeId.html), including top-level items
such as structs, but also individual statements and expressions.
A [`NodeId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_ast/node_id/struct.NodeId.html) is an identifier number that uniquely identifies an AST node within a crate.

However, because they are absolute within a crate, adding or removing a single
node in the AST causes all the subsequent [`NodeId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_ast/node_id/struct.NodeId.html)s to change.
This renders [`NodeId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_ast/node_id/struct.NodeId.html)s pretty much useless for incremental compilation, where you want as
few things as possible to change.

[`NodeId`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_ast/node_id/struct.NodeId.html)s are used in all the `rustc` bits that operate directly on the AST,
like macro expansion and name resolution (more on these over the next couple chapters).

## Parsing

The parser is defined in [`rustc_parse`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_parse/index.html), along with a
high-level interface to the lexer and some validation routines that run after macro expansion.
In particular, the [`rustc_parse::parser`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_parse/parser/index.html) contains the parser implementation.

The main entrypoint to the parser is via the various `parse_*` functions and others in
[rustc_parse](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_parse/index.html).
They let you do things like turn a [`SourceFile`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/struct.SourceFile.html)
(e.g. the source in a single file) into a token stream, create a parser from
the token stream, and then execute the parser to get a [`Crate`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_ast/ast/struct.Crate.html) (the root AST node).

To minimize the amount of copying that is done,
both [`Lexer`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_parse/lexer/struct.Lexer.html) and [`Parser`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_parse/parser/struct.Parser.html) have lifetimes which bind them to the parent [`ParseSess`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_session/parse/struct.ParseSess.html).
This contains all the information needed while parsing, as well as the [`SourceMap`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/source_map/struct.SourceMap.html) itself.

Note that while parsing, we may encounter macro definitions or invocations.
We set these aside to be expanded (see [Macro Expansion](macro-expansion/code-and-data-structures.md)).
Expansion itself may require parsing the output of a macro, which may reveal more macros to be expanded, and so on.

## More on lexical analysis

Code for lexical analysis is split between two crates:

- [`rustc_lexer`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lexer/index.html) crate is responsible for breaking a `&str` into chunks constituting tokens.
  Although it is popular to implement lexers as generated finite state machines,
  the lexer in [`rustc_lexer`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lexer/index.html) is hand-written.

- [`Lexer`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_parse/lexer/struct.Lexer.html) integrates [`rustc_lexer`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lexer/index.html) with data structures specific to `rustc`.
  Specifically,
  it adds `Span` information to tokens returned by [`rustc_lexer`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lexer/index.html) and interns identifiers.

Source: [`the-parser`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/the-parser.md).
