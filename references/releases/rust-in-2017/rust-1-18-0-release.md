# Rust 1.18.0 (2017-06-08)

## Language

- [Stabilize pub(restricted)](https://github.com/rust-lang/rust/pull/40556) `pub` can now accept a module path to
  make the item visible to just that module tree. Also accepts the keyword
  `crate` to make something public to the whole crate but not users of the
  library. Example: `pub(crate) mod utils;`. [RFC 1422](https://github.com/rust-lang/rfcs/blob/master/text/1422-pub-restricted.md).
- [Stabilize `#![windows_subsystem]` attribute](https://github.com/rust-lang/rust/pull/40870) conservative exposure of the
  `/SUBSYSTEM` linker flag on Windows platforms. [RFC 1665](https://github.com/rust-lang/rfcs/blob/master/text/1665-windows-subsystem.md).
- [Refactor of trait object type parsing](https://github.com/rust-lang/rust/pull/40043) Now `ty` in macros can accept
  types like `Write + Send`, trailing `+` are now supported in trait objects,
  and better error reporting for trait objects starting with `?Sized`.
- [0e+10 is now a valid floating point literal](https://github.com/rust-lang/rust/pull/40589)
- [Now warns if you bind a lifetime parameter to 'static](https://github.com/rust-lang/rust/pull/40734)
- [Tuples, Enum variant fields, and structs with no `repr` attribute or with
  `#[repr(Rust)]` are reordered to minimize padding and produce a smaller
  representation in some cases.](https://github.com/rust-lang/rust/pull/40377)

## Compiler

- [rustc can now emit mir with `--emit mir`](https://github.com/rust-lang/rust/pull/39891)
- [Improved LLVM IR for trivial functions](https://github.com/rust-lang/rust/pull/40367)
- [Added explanation for E0090(Wrong number of lifetimes are supplied)](https://github.com/rust-lang/rust/pull/40723)
- [rustc compilation is now 15%-20% faster](https://github.com/rust-lang/rust/pull/41469) Thanks to optimisation
  opportunities found through profiling
- [Improved backtrace formatting when panicking](https://github.com/rust-lang/rust/pull/38165)

## Libraries

- [Specialized `Vec::from_iter` being passed `vec::IntoIter`](https://github.com/rust-lang/rust/pull/40731) if the
  iterator hasn't been advanced the original `Vec` is reassembled with no actual
  iteration or reallocation.
- [Simplified HashMap Bucket interface](https://github.com/rust-lang/rust/pull/40561) provides performance
  improvements for iterating and cloning.
- [Specialize Vec::from_elem to use calloc](https://github.com/rust-lang/rust/pull/40409)
- [Fixed Race condition in fs::create_dir_all](https://github.com/rust-lang/rust/pull/39799)
- [No longer caching stdio on Windows](https://github.com/rust-lang/rust/pull/40516)
- [Optimized insertion sort in slice](https://github.com/rust-lang/rust/pull/40807) insertion sort in some cases
  2.50%~ faster and in one case now 12.50% faster.
- [Optimized `AtomicBool::fetch_nand`](https://github.com/rust-lang/rust/pull/41143)

## Stabilized APIs

- [`Child::try_wait`](../../std/process/child-struct/wait-and-try-wait.md#try_wait)
- [`HashMap::retain`](../../std/collections/hash-map/hash-map-struct/retain-and-extract-if.md#retain)
- [`HashSet::retain`](../../std/collections/hash-set/hash-set-struct/retain-and-extract-if.md#retain)
- [`PeekMut::pop`](../../alloc/collections/binary-heap/peek-mut-struct.md#pop)
- [`TcpStream::peek`](../../std/net/tcp-stream-struct/peek.md)
- [`UdpSocket::peek`](../../std/net/udp-socket-struct/peek-and-peek-from.md#peek)
- [`UdpSocket::peek_from`](../../std/net/udp-socket-struct/peek-and-peek-from.md#peek_from)

## Cargo

- [Added partial Pijul support](https://github.com/rust-lang/cargo/pull/3842) Pijul is a version control system in Rust.
  You can now create new cargo projects with Pijul using `cargo new --vcs pijul`
- [Now always emits build script warnings for crates that fail to build](https://github.com/rust-lang/cargo/pull/3847)
- [Added Android build support](https://github.com/rust-lang/cargo/pull/3885)
- [Added `--bins` and `--tests` flags](https://github.com/rust-lang/cargo/pull/3901) now you can build all programs
  of a certain type, for example `cargo build --bins` will build all
  binaries.
- [Added support for haiku](https://github.com/rust-lang/cargo/pull/3952)

## Misc

- [rustdoc can now use pulldown-cmark with the `--enable-commonmark` flag](https://github.com/rust-lang/rust/pull/40338)
- [Rust now uses the official cross compiler for NetBSD](https://github.com/rust-lang/rust/pull/40612)
- [rustdoc now accepts `#` at the start of files](https://github.com/rust-lang/rust/pull/40828)
- [Fixed jemalloc support for musl](https://github.com/rust-lang/rust/pull/41168)

## Compatibility Notes

- [Changes to how the `0` flag works in format!](https://github.com/rust-lang/rust/pull/40241) Padding zeroes are now
  always placed after the sign if it exists and before the digits. With the `#`
  flag the zeroes are placed after the prefix and before the digits.
- [Due to the struct field optimisation](https://github.com/rust-lang/rust/pull/40377), using `transmute` on structs
  that have no `repr` attribute or `#[repr(Rust)]` will no longer work. This has
  always been undefined behavior, but is now more likely to break in practice.
- [The refactor of trait object type parsing](https://github.com/rust-lang/rust/pull/40043) fixed a bug where `+` was
  receiving the wrong priority parsing things like `&for<'a> Tr<'a> + Send` as
  `&(for<'a> Tr<'a> + Send)` instead of `(&for<'a> Tr<'a>) + Send`
- [Overlapping inherent `impl`s are now a hard error](https://github.com/rust-lang/rust/pull/40728)
- [`PartialOrd` and `Ord` must agree on the ordering.](https://github.com/rust-lang/rust/issues/41270)
- [`rustc main.rs -o out --emit=asm,llvm-ir`](https://github.com/rust-lang/rust/pull/41085) Now will output
  `out.asm` and `out.ll` instead of only one of the filetypes.
- [ calling a function that returns `Self` will no longer work](https://github.com/rust-lang/rust/issues/41805) when
  the size of `Self` cannot be statically determined.
- [rustc now builds with a "pthreads" flavour of MinGW for Windows GNU](https://github.com/rust-lang/rust/pull/40805)
  this has caused a few regressions namely:

  - Changed the link order of local static/dynamic libraries (respecting the
    order on given rather than having the compiler reorder).
  - Changed how MinGW is linked, native code linked to dynamic libraries
    may require manually linking to the gcc support library (for the native
    code itself)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
