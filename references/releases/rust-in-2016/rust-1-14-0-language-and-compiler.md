# Rust 1.14.0 (2016-12-22): Language, Compiler, Compile-time Optimizations and Misc

## Language

* [`..` matches multiple tuple fields in enum variants, structs
  and tuples](https://github.com/rust-lang/rust/pull/36843). [RFC 1492](https://github.com/rust-lang/rfcs/blob/master/text/1492-dotdot-in-patterns.md).
* [Safe `fn` items can be coerced to `unsafe fn` pointers](https://github.com/rust-lang/rust/pull/37389)
* [`use *` and `use ::*` both glob-import from the crate root](https://github.com/rust-lang/rust/pull/37367)
* [It's now possible to call a `Vec<Box<Fn()>>` without explicit
  dereferencing](https://github.com/rust-lang/rust/pull/36822)

## Compiler

* [Mark enums with non-zero discriminant as non-zero](https://github.com/rust-lang/rust/pull/37224)
* [Lower-case `static mut` names are linted like other
  statics and consts](https://github.com/rust-lang/rust/pull/37162)
* [Fix ICE on some macros in const integer positions
   (e.g. `[u8; m!()]`)](https://github.com/rust-lang/rust/pull/36819)
* [Improve error message and snippet for "did you mean `x`"](https://github.com/rust-lang/rust/pull/36798)
* [Add a panic-strategy field to the target specification](https://github.com/rust-lang/rust/pull/36794)
* [Include LLVM version in `--version --verbose`](https://github.com/rust-lang/rust/pull/37200)

## Compile-time Optimizations

* [Improve macro expansion performance](https://github.com/rust-lang/rust/pull/37569)
* [Shrink `Expr_::ExprInlineAsm`](https://github.com/rust-lang/rust/pull/37445)
* [Replace all uses of SHA-256 with BLAKE2b](https://github.com/rust-lang/rust/pull/37439)
* [Reduce the number of bytes hashed by `IchHasher`](https://github.com/rust-lang/rust/pull/37427)
* [Avoid more allocations when compiling html5ever](https://github.com/rust-lang/rust/pull/37373)
* [Use `SmallVector` in `CombineFields::instantiate`](https://github.com/rust-lang/rust/pull/37322)
* [Avoid some allocations in the macro parser](https://github.com/rust-lang/rust/pull/37318)
* [Use a faster deflate setting](https://github.com/rust-lang/rust/pull/37298)
* [Add `ArrayVec` and `AccumulateVec` to reduce heap allocations
  during interning of slices](https://github.com/rust-lang/rust/pull/37270)
* [Optimize `write_metadata`](https://github.com/rust-lang/rust/pull/37267)
* [Don't process obligation forest cycles when stalled](https://github.com/rust-lang/rust/pull/37231)
* [Avoid many `CrateConfig` clones](https://github.com/rust-lang/rust/pull/37161)
* [Optimize `Substs::super_fold_with`](https://github.com/rust-lang/rust/pull/37108)
* [Optimize `ObligationForest`'s `NodeState` handling](https://github.com/rust-lang/rust/pull/36993)
* [Speed up `plug_leaks`](https://github.com/rust-lang/rust/pull/36917)

## Misc

* [Disable jemalloc on aarch64/powerpc/mips](https://github.com/rust-lang/rust/pull/37392)
* [Add support for Fuchsia OS](https://github.com/rust-lang/rust/pull/37313)
* [Detect local-rebuild by only MAJOR.MINOR version](https://github.com/rust-lang/rust/pull/37273)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
