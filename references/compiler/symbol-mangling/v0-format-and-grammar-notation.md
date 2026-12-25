# v0 Symbol Format: properties, extensions and grammar notation

## v0 Symbol Format

The v0 mangling format was introduced in [RFC 2603](https://rust-lang.github.io/rfcs/2603-rust-symbol-name-mangling-v0.html).
It has the following properties:

- It provides an unambiguous string encoding for everything that can end up in a binary's symbol table.
- It encodes information about generic parameters in a reversible way.
- The mangled symbols are *decodable* such that the demangled form should be easily identifiable as some concrete instance of e.g. a polymorphic function.
- It has a consistent definition that does not rely on pretty-printing certain language constructs.
- Symbols can be restricted to only consist of the characters `A-Z`, `a-z`, `0-9`, and `_`.
  This helps ensure that it is platform-independent,
  where other characters might have special meaning in some context (e.g. `.` for MSVC `DEF` files).
  Unicode symbols are optionally supported.
- It tries to stay efficient, avoiding unnecessarily long names,
  and avoiding computationally expensive operations to demangle.

The v0 format is not intended to be compatible with other mangling schemes (such as C++).

The v0 format is not presented as a stable ABI for Rust.
This format is currently intended to be well-defined enough that a demangler can produce a reasonable human-readable form of the symbol.
There are several implementation-defined portions that result in it not being possible to entirely predict how a given Rust entity will be encoded.

The sections below define the encoding of a v0 symbol.
There is no standardized demangled form of the symbols,
though suggestions are provided for how to demangle a symbol.
Implementers may choose to demangle in different ways.

## Extensions

This format may be extended in the future to add new tags as Rust is extended with new language items.
To be forward compatible, demanglers should gracefully handle symbols that have encodings where it encounters a tag character not described in this document.
For example, they may fall back to displaying the mangled symbol.
The format may be extended anywhere there is a tag character, such as the [type](type-tags-for-basic-types.md) rule.
The meaning of existing tags and encodings will not be changed.

## Grammar notation

The format of an encoded symbol is illustrated as a context free grammar in an extended BNF-like syntax.
A consolidated summary can be found in the [Symbol grammar summary](symbol-grammar-for-paths-types-and-constants.md).

| Name | Syntax | Example | Description |
|------|--------|---------|-------------|
| Rule | →      | A → *B* *C* | A production. |
| Concatenation | whitespace | A → *B* *C* *D* | Individual elements in sequence left-to-right. |
| Alternative | \| | A → *B* \| *C* | Matches either one or the other. |
| Grouping | () | A → *B* (*C* \| *D*) *E* | Groups multiple elements as one. |
| Repetition | {} | A → {*B*} | Repeats the enclosed zero or more times. |
| Option | <sub>opt</sub> | A → *B*<sub>opt</sub> *C* | An optional element. |
| Literal | `monospace` | A → `G` | A terminal matching the exact characters case-sensitive. |

Source: [`v0`](https://doc.rust-lang.org/1.100.1/rustc/symbol-mangling/v0.html).
