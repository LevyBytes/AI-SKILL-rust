# Rust 1.23.0 (2018-01-04)

## Language

- [Arbitrary `auto` traits are now permitted in trait objects.](https://github.com/rust-lang/rust/pull/45772)
- [rustc now uses subtyping on the left hand side of binary operations.](https://github.com/rust-lang/rust/pull/45435)
  Which should fix some confusing errors in some operations.

## Compiler

- [Enabled `TrapUnreachable` in LLVM which should mitigate the impact of
  undefined behavior.](https://github.com/rust-lang/rust/pull/45920)
- [rustc now suggests renaming import if names clash.](https://github.com/rust-lang/rust/pull/45660)
- [Display errors/warnings correctly when there are zero-width or
  wide characters.](https://github.com/rust-lang/rust/pull/45711)
- [rustc now avoids unnecessary copies of arguments that are
  simple bindings](https://github.com/rust-lang/rust/pull/45380) This should improve memory usage on average by 5-10%.
- [Updated musl used to build musl rustc to 1.1.17](https://github.com/rust-lang/rust/pull/45393)

## Libraries

- [Allow a trailing comma in `assert_eq/ne` macro](https://github.com/rust-lang/rust/pull/45887)
- [Implement Hash for raw pointers to unsized types](https://github.com/rust-lang/rust/pull/45483)
- [impl `From<*mut T>` for `AtomicPtr<T>`](https://github.com/rust-lang/rust/pull/45610)
- [impl `From<usize/isize>` for `AtomicUsize/AtomicIsize`.](https://github.com/rust-lang/rust/pull/45610)
- [Removed the `T: Sync` requirement for `RwLock<T>: Send`](https://github.com/rust-lang/rust/pull/45267)
- [Removed `T: Sized` requirement for `{<*const T>, <*mut T>}::as_ref`
  and `<*mut T>::as_mut`](https://github.com/rust-lang/rust/pull/44932)
- [Optimized `Thread::{park, unpark}` implementation](https://github.com/rust-lang/rust/pull/45524)
- [Improved `SliceExt::binary_search` performance.](https://github.com/rust-lang/rust/pull/45333)
- [impl `FromIterator<()>` for `()`](https://github.com/rust-lang/rust/pull/45379)
- [Copied `AsciiExt` trait methods to primitive types.](https://github.com/rust-lang/rust/pull/44042) Use of `AsciiExt`
  is now deprecated.

## Cargo

- [Cargo now supports uninstallation of multiple packages](https://github.com/rust-lang/cargo/pull/4561)
  eg. `cargo uninstall foo bar` uninstalls `foo` and `bar`.
- [Added unit test checking to `cargo check`](https://github.com/rust-lang/cargo/pull/4592)
- [Cargo now lets you install a specific version
  using `cargo install --version`](https://github.com/rust-lang/cargo/pull/4637)

## Misc

- [Releases now ship with the Cargo book documentation.](https://github.com/rust-lang/rust/pull/45692)
- [rustdoc now prints rendering warnings on every run.](https://github.com/rust-lang/rust/pull/45324)

## Compatibility Notes

- [Changes have been made to type equality to make it more correct,
  in rare cases this could break some code.](https://github.com/rust-lang/rust/pull/45853) [Tracking issue for
  further information](https://github.com/rust-lang/rust/issues/45852)
- [`char::escape_debug` now uses Unicode 10 over 9.](https://github.com/rust-lang/rust/pull/45571)
- [Upgraded Android SDK to 27, and NDK to r15c.](https://github.com/rust-lang/rust/pull/45580) This drops support for
  Android 9, the minimum supported version is Android 14.
- [Bumped the minimum LLVM to 3.9](https://github.com/rust-lang/rust/pull/45326)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
