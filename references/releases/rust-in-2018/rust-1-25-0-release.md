# Rust 1.25.0 (2018-03-29)

## Language

- [The `#[repr(align(x))]` attribute is now stable.](https://github.com/rust-lang/rust/pull/47006) [RFC 1358](https://github.com/rust-lang/rfcs/pull/1358)
- [You can now use nested groups of imports.](https://github.com/rust-lang/rust/pull/47948)
  e.g. `use std::{fs::File, io::Read, path::{Path, PathBuf}};`
- [You can now have `|` at the start of a match arm.](https://github.com/rust-lang/rust/pull/47947) e.g.

```rust
enum Foo { A, B, C }

fn main() {
    let x = Foo::A;
    match x {
        | Foo::A
        | Foo::B => println!("AB"),
        | Foo::C => println!("C"),
    }
}
```

## Compiler

- [Upgraded to LLVM 6.](https://github.com/rust-lang/rust/pull/47828)
- [Added `-C lto=val` option.](https://github.com/rust-lang/rust/pull/47521)
- [Added `i586-unknown-linux-musl` target](https://github.com/rust-lang/rust/pull/47282)

## Libraries

- [Impl Send for `process::Command` on Unix.](https://github.com/rust-lang/rust/pull/47760)
- [Impl PartialEq and Eq for `ParseCharError`.](https://github.com/rust-lang/rust/pull/47790)
- [`UnsafeCell::into_inner` is now safe.](https://github.com/rust-lang/rust/pull/47204)
- [Implement libstd for CloudABI.](https://github.com/rust-lang/rust/pull/47268)
- [`Float::{from_bits, to_bits}` is now available in libcore.](https://github.com/rust-lang/rust/pull/46931)
- [Implement `AsRef<Path>` for Component](https://github.com/rust-lang/rust/pull/46985)
- [Implemented `Write` for `Cursor<&mut Vec<u8>>`](https://github.com/rust-lang/rust/pull/46830)
- [Moved `Duration` to libcore.](https://github.com/rust-lang/rust/pull/46666)

## Stabilized APIs

- [`Location::column`](../../core/panic/location-struct/line-and-column.md#column)
- [`ptr::NonNull`](../../core/ptr/non-null-struct/non-null-struct.md)

The following functions can now be used in a constant expression.
eg. `static MINUTE: Duration = Duration::from_secs(60);`

- [`Duration::new`](https://github.com/rust-lang/rust/pull/47300)
- [`Duration::from_secs`](https://github.com/rust-lang/rust/pull/47300)
- [`Duration::from_millis`](https://github.com/rust-lang/rust/pull/47300)

## Cargo

- [`cargo new` no longer removes `rust` or `rs` prefixes/suffixes.](https://github.com/rust-lang/cargo/pull/5013)
- [`cargo new` now defaults to creating a binary crate, instead of a
  library crate.](https://github.com/rust-lang/cargo/pull/5029)

## Misc

- [Rust by example is now shipped with new releases](https://github.com/rust-lang/rust/pull/46196)

## Compatibility Notes

- [Deprecated `net::lookup_host`.](https://github.com/rust-lang/rust/pull/47510)
- [`rustdoc` has switched to pulldown as the default markdown renderer.](https://github.com/rust-lang/rust/pull/47398)
- The borrow checker was sometimes incorrectly permitting overlapping borrows
  around indexing operations (see [#47349](https://github.com/rust-lang/rust/pull/47349)). This has been fixed (which also
  enabled some correct code that used to cause errors (e.g. [#33903](https://github.com/rust-lang/rust/pull/33903) and [#46095](https://github.com/rust-lang/rust/pull/46095)).
- [Removed deprecated unstable attribute `#[simd]`.](https://github.com/rust-lang/rust/pull/47251)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
