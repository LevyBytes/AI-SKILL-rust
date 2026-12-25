# Rust 1.20.0 (2017-08-31): Language and Compiler

## Language

- [Associated constants are now stabilised.](https://github.com/rust-lang/rust/pull/42809)
- [A lot of macro bugs are now fixed.](https://github.com/rust-lang/rust/pull/42913)

## Compiler

- [Struct fields are now properly coerced to the expected field type.](https://github.com/rust-lang/rust/pull/42807)
- [Enabled wasm LLVM backend](https://github.com/rust-lang/rust/pull/42571) WASM can now be built with the
  `wasm32-experimental-emscripten` target.
- [Changed some of the error messages to be more helpful.](https://github.com/rust-lang/rust/pull/42033)
- [Add support for RELRO(RELocation Read-Only) for platforms that support
  it.](https://github.com/rust-lang/rust/pull/43170)
- [rustc now reports the total number of errors on compilation failure](https://github.com/rust-lang/rust/pull/43015)
  previously this was only the number of errors in the pass that failed.
- [Expansion in rustc has been sped up 29x.](https://github.com/rust-lang/rust/pull/42533)
- [added `msp430-none-elf` target.](https://github.com/rust-lang/rust/pull/43099)
- [rustc will now suggest one-argument enum variant to fix type mismatch when
  applicable](https://github.com/rust-lang/rust/pull/43178)
- [Fixes backtraces on Redox](https://github.com/rust-lang/rust/pull/43228)
- [rustc now identifies different versions of same crate when absolute paths of
  different types match in an error message.](https://github.com/rust-lang/rust/pull/42826)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
