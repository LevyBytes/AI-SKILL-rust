# Rust 1.30.0 (2018-10-25)

## Language

- [Procedural macros are now available.](https://github.com/rust-lang/rust/pull/52081/) These kinds of macros allow for
  more powerful code generation. There is a [new chapter available](https://doc.rust-lang.org/nightly/book/2018-edition/ch19-06-macros.html)
  in the Rust Programming Language book that goes further in depth.
- [You can now use keywords as identifiers using the raw identifiers
  syntax (`r#`),](https://github.com/rust-lang/rust/pull/53236/) e.g. `let r#for = true;`
- [Using anonymous parameters in traits is now deprecated with a warning and
  will be a hard error in the 2018 edition.](https://github.com/rust-lang/rust/pull/53272/)
- [You can now use `crate` in paths.](https://github.com/rust-lang/rust/pull/54404/) This allows you to refer to the
  crate root in the path, e.g. `use crate::foo;` refers to `foo` in `src/lib.rs`.
- [Using a external crate no longer requires being prefixed with `::`.](https://github.com/rust-lang/rust/pull/54404/)
  Previously, using a external crate in a module without a use statement
  required `let json = ::serde_json::from_str(foo);` but can now be written
  as `let json = serde_json::from_str(foo);`.
- [You can now apply the `#[used]` attribute to static items to prevent the
  compiler from optimising them away, even if they appear to be unused,](https://github.com/rust-lang/rust/pull/51363/)
  e.g. `#[used] static FOO: u32 = 1;`
- [You can now import and reexport macros from other crates with the `use`
  syntax.](https://github.com/rust-lang/rust/pull/50911/) Macros exported with `#[macro_export]` are now placed into
  the root module of the crate. If your macro relies on calling other local
  macros, it is recommended to export with the
  `#[macro_export(local_inner_macros)]` attribute so users won't have to import
  those macros.
- [You can now catch visibility keywords (e.g. `pub`, `pub(crate)`) in macros
  using the `vis` specifier.](https://github.com/rust-lang/rust/pull/53370/)
- [Non-macro attributes now allow all forms of literals, not just
  strings.](https://github.com/rust-lang/rust/pull/53044/) Previously, you would write `#[attr("true")]`, and you can now
  write `#[attr(true)]`.
- [You can now specify a function to handle a panic in the Rust runtime with the
  `#[panic_handler]` attribute.](https://github.com/rust-lang/rust/pull/51366/)

## Compiler

- [Added the `riscv32imc-unknown-none-elf` target.](https://github.com/rust-lang/rust/pull/53822/)
- [Added the `aarch64-unknown-netbsd` target](https://github.com/rust-lang/rust/pull/53165/)
- [Upgraded to LLVM 8.](https://github.com/rust-lang/rust/pull/53611/)

## Libraries

- [`ManuallyDrop` now allows the inner type to be unsized.](https://github.com/rust-lang/rust/pull/53033/)

## Stabilized APIs

- [`Ipv4Addr::BROADCAST`](../../core/net/ipv4-addr-struct/broadcast-and-is-broadcast.md#broadcast)
- [`Ipv4Addr::LOCALHOST`](../../core/net/ipv4-addr-struct/localhost-and-is-loopback.md#localhost)
- [`Ipv4Addr::UNSPECIFIED`](../../core/net/ipv4-addr-struct/unspecified-and-is-unspecified.md#unspecified)
- [`Ipv6Addr::LOCALHOST`](../../core/net/ipv6-addr-struct/localhost-and-is-loopback.md#localhost)
- [`Ipv6Addr::UNSPECIFIED`](../../core/net/ipv6-addr-struct/unspecified-and-is-unspecified.md#unspecified)
- [`Iterator::find_map`](../../core/iter/iterator-trait/searching/find-and-find-map.md#find_map)

  The following methods are replacement methods for `trim_left`, `trim_right`,
  `trim_left_matches`, and `trim_right_matches`, which will be deprecated
  in 1.33.0:
- [`str::trim_end_matches`](../../core/primitive-types/str-type/trimming/trim-start-matches-and-trim-end-matches.md#trim_end_matches)
- [`str::trim_end`](../../core/primitive-types/str-type/trimming/trim-start-and-trim-end.md#trim_end)
- [`str::trim_start_matches`](../../core/primitive-types/str-type/trimming/trim-start-matches-and-trim-end-matches.md#trim_start_matches)
- [`str::trim_start`](../../core/primitive-types/str-type/trimming/trim-start-and-trim-end.md#trim_start)

## Cargo

- [`cargo run` doesn't require specifying a package in workspaces.](https://github.com/rust-lang/cargo/pull/5877/)
- [`cargo doc` now supports `--message-format=json`.](https://github.com/rust-lang/cargo/pull/5878/) This is
  equivalent to calling `rustdoc --error-format=json`.
- [Cargo will now provide a progress bar for builds.](https://github.com/rust-lang/cargo/pull/5995/)

## Misc

- [`rustdoc` allows you to specify what edition to treat your code as with the
  `--edition` option.](https://github.com/rust-lang/rust/pull/54057/)
- [`rustdoc` now has the `--color` (specify whether to output color) and
  `--error-format` (specify error format, e.g. `json`) options.](https://github.com/rust-lang/rust/pull/53003/)
- [We now distribute a `rust-gdbgui` script that invokes `gdbgui` with Rust
  debug symbols.](https://github.com/rust-lang/rust/pull/53774/)
- [Attributes from Rust tools such as `rustfmt` or `clippy` are now
  available,](https://github.com/rust-lang/rust/pull/53459/) e.g. `#[rustfmt::skip]` will skip formatting the next item.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
