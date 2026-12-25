# Rust 1.42.0 (2020-03-12)

## Language

- [You can now use the slice pattern syntax with subslices.](https://github.com/rust-lang/rust/pull/67712/) e.g.
  ```rust
  fn foo(words: &[&str]) {
      match words {
          ["Hello", "World", "!", ..] => println!("Hello World!"),
          ["Foo", "Bar", ..] => println!("Baz"),
          rest => println!("{:?}", rest),
      }
  }
  ```
- [You can now use `#[repr(transparent)]` on univariant `enum`s.](https://github.com/rust-lang/rust/pull/68122/) Meaning
  that you can create an enum that has the exact layout and ABI of the type
  it contains.
- [You can now use outer attribute procedural macros on inline modules.](https://github.com/rust-lang/rust/pull/64273/)
- [There are some *syntax-only* changes:](https://github.com/rust-lang/rust/pull/67131/)
   - `default` is syntactically allowed before items in `trait` definitions.
   - Items in `impl`s (i.e. `const`s, `type`s, and `fn`s) may syntactically
     leave out their bodies in favor of `;`.
   - Bounds on associated types in `impl`s are now syntactically allowed
     (e.g. `type Foo: Ord;`).
   - `...` (the C-variadic type) may occur syntactically directly as the type of
      any function parameter.

  These are still rejected *semantically*, so you will likely receive an error
  but these changes can be seen and parsed by procedural macros and
  conditional compilation.

## Compiler

- [Added tier 2\* support for `armv7a-none-eabi`.](https://github.com/rust-lang/rust/pull/68253/)
- [Added tier 2 support for `riscv64gc-unknown-linux-gnu`.](https://github.com/rust-lang/rust/pull/68339/)
- [`Option::{expect,unwrap}` and
   `Result::{expect, expect_err, unwrap, unwrap_err}` now produce panic messages
   pointing to the location where they were called, rather than
   `core`'s internals. ](https://github.com/rust-lang/rust/pull/67887/)

\* Refer to Rust's [platform support page](../../compiler/platform-support/target-lists/what-the-tiers-mean.md) for more
information on Rust's tiered platform support.

## Libraries

- [`iter::Empty<T>` now implements `Send` and `Sync` for any `T`.](https://github.com/rust-lang/rust/pull/68348/)
- [`Pin::{map_unchecked, map_unchecked_mut}` no longer require the return type
   to implement `Sized`.](https://github.com/rust-lang/rust/pull/67935/)
- [`io::Cursor` now derives `PartialEq` and `Eq`.](https://github.com/rust-lang/rust/pull/67233/)
- [`Layout::new` is now `const`.](https://github.com/rust-lang/rust/pull/66254/)
- [Added Standard Library support for `riscv64gc-unknown-linux-gnu`.](https://github.com/rust-lang/rust/pull/66899/)

## Stabilized APIs

- [`CondVar::wait_while`](../../std/sync/poison/condvar-struct/wait-while.md)
- [`CondVar::wait_timeout_while`](../../std/sync/poison/condvar-struct/wait-timeout-while.md)
- [`DebugMap::key`](../../core/fmt/debug-map-struct/key-and-value.md#key)
- [`DebugMap::value`](../../core/fmt/debug-map-struct/key-and-value.md#value)
- [`ManuallyDrop::take`](../../core/mem/manually-drop-struct/into-inner-and-take.md#take)
- [`matches!`](../../core/macros/matches-macro.md)
- [`ptr::slice_from_raw_parts_mut`](../../core/ptr/slice-from-raw-parts.md)
- [`ptr::slice_from_raw_parts`](../../core/ptr/slice-from-raw-parts.md)

## Cargo

- [You no longer need to include `extern crate proc_macro;` to be able to
  `use proc_macro;` in the `2018` edition.](https://github.com/rust-lang/cargo/pull/7700)

## Compatibility Notes

- [`Error::description` has been deprecated, and its use will now produce a
  warning.](https://github.com/rust-lang/rust/pull/66919/) It's recommended to use `Display`/`to_string` instead.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
