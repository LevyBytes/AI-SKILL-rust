# Rust releases of 2015

- Open when checking what Rust 1.2.0 changed: the `matches` and `rmatches` methods on `str` return iterators over substring matches; `Cell` and `RefCell` both implement `Eq`. [Rust 1.2.0 (2015-08-07)](rust-1-2-0-release.md).
- Open when checking what Rust 1.1.0 changed: the `str::split_whitespace` method splits a string on unicode whitespace boundaries; on Unix, `std::os::unix::symlink` creates symlinks. [Rust 1.1.0 (2015-06-25)](rust-1-1-0-release.md).
- Open when tracing the second 1.0 preview: feature gates for the standard library, `<T as Trait>::X` paths and the split of `Show`. [Rust 1.0.0-alpha.2 (2015-02-20)](rust-1-0-0-alpha-2-release.md).

## Rust 1.5.0

- Open when a short overview of Rust 1.5.0 is enough: crates with wildcard (`*`) dependencies will emit warnings when published. [Rust 1.5.0 (2015-12-10): Highlights](rust-1-5-0-highlights.md).
- Open when an upgrade to Rust 1.5.0 breaks a build, adds warnings or changes behavior: implementations of `AsRef` and `AsMut` were added to `Box`, `Rc`, and `Arc`; correct a bug in Rc/Arc that caused dropck to be unaware that they could drop their content. [Rust 1.5.0 (2015-12-10): Breaking Changes](rust-1-5-0-breaking-changes.md).
- Open when checking whether language rules or `rustc` changed in Rust 1.5.0: the `improper_ctypes` lint no longer warns about using `isize` and `usize` in FFI; crate metadata size was reduced by 20%; Rust has preliminary support for rumprun kernels. [Rust 1.5.0 (2015-12-10): Language and Miscellaneous](rust-1-5-0-language-and-compiler.md).
- Open when library behavior or trait implementations differ since Rust 1.5.0: `Arc<T>` and `Rc<T>` are covariant with respect to `T` instead of invariant; `Default` is implemented for mutable slices; `FromStr` is implemented for `SockAddrV4` and `SockAddrV6`. [Rust 1.5.0 (2015-12-10): Libraries](rust-1-5-0-libraries.md).

## Rust 1.4.0

- Open when checking whether language rules or `rustc` changed in Rust 1.4.0: binops work correctly on fat pointers; the compiler no longer uses the 'morestack' feature to prevent stack overflow; the compiler matches traits faster when projections are involved. [Rust 1.4.0 (2015-10-29): Highlights, Language and Miscellaneous](rust-1-4-0-language-and-compiler.md).
- Open when an upgrade to Rust 1.4.0 breaks a build, adds warnings or changes behavior: the `str::lines` and `BufRead::lines` iterators treat `\r\n` as line breaks in addition to `\n`; loans of `'static` lifetime extend to the end of a function. [Rust 1.4.0 (2015-10-29): Breaking Changes](rust-1-4-0-breaking-changes.md).
- Open when library behavior or trait implementations differ since Rust 1.4.0: reverse-searching strings is faster with the 'two-way' algorithm; `std::io::copy` allows `?Sized` arguments; `Default` is implemented for arrays up to `[T; 32]`. [Rust 1.4.0 (2015-10-29): Libraries](rust-1-4-0-libraries.md).

## Rust 1.3.0

- Open when a short overview of Rust 1.3.0 is enough: the new object lifetime defaults have been turned on after a cycle of warnings about the change; the `Duration` API, has been stabilized. [Rust 1.3.0 (2015-09-17): Highlights](rust-1-3-0-highlights.md).
- Open when an upgrade to Rust 1.3.0 breaks a build, adds warnings or changes behavior: the new object lifetime defaults have been turned on after a cycle of warnings about the change; the behavior of `size_of_val` and `align_of_val` is more sane for dynamically sized types. [Rust 1.3.0 (2015-09-17): Breaking Changes](rust-1-3-0-breaking-changes.md).
- Open when checking whether language rules or `rustc` changed in Rust 1.3.0: the new object lifetime defaults have been turned on after a cycle of warnings about the change; on Fedora-based systems installation will properly configure the dynamic linker. [Rust 1.3.0 (2015-09-17): Language and Misc](rust-1-3-0-language-and-compiler.md).
- Open when library behavior or trait implementations differ since Rust 1.3.0: `Box<str>` and `Box<[T]>` both implement `Clone`; `CStr` implements `Debug`; `AtomicPtr` implements `Debug`. [Rust 1.3.0 (2015-09-17): Libraries](rust-1-3-0-libraries.md).

## Rust 1.0.0

- Open when a short overview of Rust 1.0.0 is enough: the vast majority of the standard library is now `#[stable]`; arithmetic on basic integer types now checks for overflow in debug builds. [Rust 1.0.0 (2015-05-15): Highlights](rust-1-0-0-highlights.md).
- Open when checking whether language rules changed in Rust 1.0.0: lifetime shadowing is an error; `Send` no longer implies `'static`; UFCS now supports trait-less associated paths like `MyType::default()`. [Rust 1.0.0 (2015-05-15): Language](rust-1-0-0-language.md).
- Open when library behavior or trait implementations differ since Rust 1.0.0: the `thread_local` module has been renamed to `std::thread`; the methods of `IteratorExt` have been moved to the `Iterator` trait itself; the `FromError` trait was removed in favor of `From`. [Rust 1.0.0 (2015-05-15): Libraries](rust-1-0-0-libraries.md).
- Open when checking what Rust 1.0.0 changed for other tools: rustdoc has received a number of improvements focused on completion and polish; metadata was tuned, shrinking binaries by 27%. [Rust 1.0.0 (2015-05-15): Misc](rust-1-0-0-misc.md).

## Rust 1.0.0-alpha

- Open when tracing what the first 1.0 preview declared finished: a feature complete language, `isize` and `usize` in place of `int` and `uint`, and half of the standard library. [Rust 1.0.0-alpha (2015-01-09): highlights](rust-1-0-0-alpha-highlights.md).
- Open when tracing the 1.0 alpha: associated types, redesigned closures, explicit `Copy`, stable `macro_rules!` and the removed runtime. [Rust 1.0.0-alpha (2015-01-09): language changes](rust-1-0-0-alpha-language.md).
- Open when tracing the 1.0 alpha libraries: error handling, `fail!` renamed to `panic!`, the `Show` formatter and flexible target specifications. [Rust 1.0.0-alpha (2015-01-09): library, tooling and miscellaneous changes](rust-1-0-0-alpha-libraries-and-tooling.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
