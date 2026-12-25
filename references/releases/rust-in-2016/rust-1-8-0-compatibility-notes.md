# Rust 1.8.0 (2016-04-14): Compatibility Notes

* [Unstable compiler flags have been further restricted](https://github.com/rust-lang/rust/pull/31793). Since
  1.0 `-Z` flags have been considered unstable, and other flags that
  were considered unstable additionally required passing `-Z unstable-options` to access. Unlike unstable language and library
  features though, these options have been accessible on the stable
  release channel. Going forward, *new unstable flags will not be
  available on the stable release channel*, and old unstable flags
  will warn about their usage. In the future, all unstable flags will
  be unavailable on the stable release channel.
* [It is no longer possible to `match` on empty enum variants using
  the `Variant(..)` syntax](https://github.com/rust-lang/rust/pull/31757). This has been a warning since 1.6.
* The Unix-specific `MetadataExt` traits, including
  `os::unix::fs::MetadataExt`, which expose values such as inode
  numbers [no longer return platform-specific types](https://github.com/rust-lang/rust/pull/31551), but
  instead return widened integers. [RFC 1415](https://github.com/rust-lang/rfcs/blob/master/text/1415-trim-std-os.md).
* [Modules sourced from the filesystem cannot appear within arbitrary
  blocks, but only within other modules](https://github.com/rust-lang/rust/pull/31534).
* [`--cfg` compiler flags are parsed strictly as identifiers](https://github.com/rust-lang/rust/pull/31530).
* On Unix, [stack overflow triggers a runtime abort instead of a
  SIGSEGV](https://github.com/rust-lang/rust/pull/31333).
* [`Command::spawn` and its equivalents return an error if any of
  its command-line arguments contain interior `NUL`s](https://github.com/rust-lang/rust/pull/31056).
* [Tuple and unit enum variants from other crates are in the type
  namespace](https://github.com/rust-lang/rust/pull/30882).
* [On Windows `rustc` emits `.lib` files for the `staticlib` library
  type instead of `.a` files](https://github.com/rust-lang/rust/pull/29520). Additionally, for the MSVC
  toolchain, `rustc` emits import libraries named `foo.dll.lib`
  instead of `foo.lib`.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
