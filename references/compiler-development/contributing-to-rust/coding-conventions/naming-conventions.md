# Naming conventions: `cx`, `'tcx` and `krate`

Apart from normal Rust style/naming conventions, there are also some specific to the compiler.

- `cx` tends to be short for "context" and is often used as a suffix.
  For example, `tcx` is a common name for the [Typing Context](../../analysis/the-ty-module-representing-types/ty-vs-hir-ty.md).

- [`'tcx`](../../analysis/the-ty-module-representing-types/ty-vs-hir-ty.md) is used as the lifetime name for the Typing Context.

- Because `crate` is a keyword, if you need a variable to represent something
  crate-related, often the spelling is changed to `krate`.

Source: [`conventions`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/conventions.md#naming-conventions).
