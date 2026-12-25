# Eager expansion of macro arguments

_Eager expansion_ means we expand the arguments of a macro invocation before
the macro invocation itself.
This is implemented only for a few special
built-in macros that expect literals; expanding arguments first for some of
these macro results in a smoother user experience.
As an example, consider the following:

```rust,ignore
macro bar($i: ident) { $i }
macro foo($i: ident) { $i }

foo!(bar!(baz));
```

A lazy-expansion would expand `foo!` first.
An eager-expansion would expand `bar!` first.

Eager-expansion is not a generally available feature of Rust.
Implementing eager-expansion more generally would be challenging, so we implement it for a
few special built-in macros for the sake of user-experience.
The built-in macros are implemented in [`rustc_builtin_macros`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_builtin_macros/index.html), along with some other
early code generation facilities like injection of standard library imports or
generation of test harness.
There are some additional helpers for building AST fragments in [`rustc_expand::build`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_expand/build/index.html).
Eager-expansion generally performs a subset of the things that lazy (normal) expansion does.
It is done by invoking [`fully_expand_fragment`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_expand/expand/struct.MacroExpander.html#method.fully_expand_fragment) on only part of a crate (as opposed
to the whole crate, like we normally do).

Source: [`macro-expansion`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/macro-expansion.md#eager-expansion).
