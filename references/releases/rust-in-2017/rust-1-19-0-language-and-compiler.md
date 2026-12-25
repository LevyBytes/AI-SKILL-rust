# Rust 1.19.0 (2017-07-20): Language and Compiler

## Language

- [Numeric fields can now be used for creating tuple structs.](https://github.com/rust-lang/rust/pull/41145) [RFC 1506](https://github.com/rust-lang/rfcs/pull/1506)
  For example `struct Point(u32, u32); let x = Point { 0: 7, 1: 0 };`.
- [Macro recursion limit increased to 1024 from 64.](https://github.com/rust-lang/rust/pull/41676)
- [Added lint for detecting unused macros.](https://github.com/rust-lang/rust/pull/41907)
- [`loop` can now return a value with `break`.](https://github.com/rust-lang/rust/pull/42016) [RFC 1624](https://github.com/rust-lang/rfcs/pull/1624)
  For example: `let x = loop { break 7; };`
- [C compatible `union`s are now available.](https://github.com/rust-lang/rust/pull/42068) [RFC 1444](https://github.com/rust-lang/rfcs/pull/1444) They can only
  contain `Copy` types and cannot have a `Drop` implementation.
  Example: `union Foo { bar: u8, baz: usize }`
- [Non capturing closures can now be coerced into `fn`s,](https://github.com/rust-lang/rust/pull/42162) [RFC 1558](https://github.com/rust-lang/rfcs/pull/1558)
  Example: `let foo: fn(u8) -> u8 = |v: u8| { v };`

## Compiler

- [Add support for bootstrapping the Rust compiler toolchain on Android.](https://github.com/rust-lang/rust/pull/41370)
- [Change `arm-linux-androideabi` to correspond to the `armeabi`
  official ABI.](https://github.com/rust-lang/rust/pull/41656) If you wish to continue targeting the `armeabi-v7a` ABI
  you should use `--target armv7-linux-androideabi`.
- [Fixed ICE when removing a source file between compilation sessions.](https://github.com/rust-lang/rust/pull/41873)
- [Minor optimisation of string operations.](https://github.com/rust-lang/rust/pull/42037)
- [Compiler error message is now `aborting due to previous error(s)` instead of
  `aborting due to N previous errors`](https://github.com/rust-lang/rust/pull/42150) This was previously inaccurate and
  would only count certain kinds of errors.
- [The compiler now supports Visual Studio 2017](https://github.com/rust-lang/rust/pull/42225)
- [The compiler is now built against LLVM 4.0.1 by default](https://github.com/rust-lang/rust/pull/42948)
- [Added a lot](https://github.com/rust-lang/rust/pull/42264) of [new error codes](https://github.com/rust-lang/rust/pull/42302)
- [Added `target-feature=+crt-static` option](https://github.com/rust-lang/rust/issues/37406) [RFC 1721](https://github.com/rust-lang/rfcs/pull/1721) Which allows
  libraries with C Run-time Libraries(CRT) to be statically linked.
- [Fixed various ARM codegen bugs](https://github.com/rust-lang/rust/pull/42740)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
