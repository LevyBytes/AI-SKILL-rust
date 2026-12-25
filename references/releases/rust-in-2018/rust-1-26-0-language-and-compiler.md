# Rust 1.26.0 (2018-05-10): Language and Compiler

## Language

- [Closures now implement `Copy` and/or `Clone` if all captured variables
  implement either or both traits.](https://github.com/rust-lang/rust/pull/49299)
- [The inclusive range syntax e.g. `for x in 0..=10` is now stable.](https://github.com/rust-lang/rust/pull/47813)
- [The `'_` lifetime is now stable. The underscore lifetime can be used anywhere a
  lifetime can be elided.](https://github.com/rust-lang/rust/pull/49458)
- [`impl Trait` is now stable allowing you to have abstract types in returns
   or in function parameters.](https://github.com/rust-lang/rust/pull/49255) E.g. `fn foo() -> impl Iterator<Item=u8>` or
  `fn open(path: impl AsRef<Path>)`.
- [Pattern matching will now automatically apply dereferences.](https://github.com/rust-lang/rust/pull/49394)
- [128-bit integers in the form of `u128` and `i128` are now stable.](https://github.com/rust-lang/rust/pull/49101)
- [`main` can now return `Result<(), E: Debug>`](https://github.com/rust-lang/rust/pull/49162) in addition to `()`.
- [A lot of operations are now available in a const context.](https://github.com/rust-lang/rust/pull/46882) E.g. You
  can now index into constant arrays, reference and dereference into constants,
  and use tuple struct constructors.
- [Fixed entry slice patterns are now stable.](https://github.com/rust-lang/rust/pull/48516) E.g.
  ```rust
  let points = [1, 2, 3, 4];
  match points {
      [1, 2, 3, 4] => println!("All points were sequential."),
      _ => println!("Not all points were sequential."),
  }
  ```

## Compiler

- [LLD is now used as the default linker for `wasm32-unknown-unknown`.](https://github.com/rust-lang/rust/pull/48125)
- [Fixed exponential projection complexity on nested types.](https://github.com/rust-lang/rust/pull/48296)
  This can provide up to a ~12% reduction in compile times for certain crates.
- [Added the `--remap-path-prefix` option to rustc.](https://github.com/rust-lang/rust/pull/48359) Allowing you
  to remap path prefixes outputted by the compiler.
- [Added `powerpc-unknown-netbsd` target.](https://github.com/rust-lang/rust/pull/48281)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
