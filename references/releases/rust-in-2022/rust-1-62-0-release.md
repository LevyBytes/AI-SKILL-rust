# Rust 1.62.0 (2022-06-30)

## Language

- [Stabilize `#[derive(Default)]` on enums with a `#[default]` variant](https://github.com/rust-lang/rust/pull/94457/)
- [Teach flow sensitive checks that visibly uninhabited call expressions never return](https://github.com/rust-lang/rust/pull/93313/)
- [Fix constants not getting dropped if part of a diverging expression](https://github.com/rust-lang/rust/pull/94775/)
- [Support unit struct/enum variant in destructuring assignment](https://github.com/rust-lang/rust/pull/95380/)
- [Remove mutable_borrow_reservation_conflict lint and allow the code pattern](https://github.com/rust-lang/rust/pull/96268/)
- [`const` functions may now specify `extern "C"` or `extern "Rust"`](https://github.com/rust-lang/rust/pull/95346/)

## Compiler

- [linker: Stop using whole-archive on dependencies of dylibs](https://github.com/rust-lang/rust/pull/96436/)
- [Make `unaligned_references` lint deny-by-default](https://github.com/rust-lang/rust/pull/95372/)
  This lint is also a future compatibility lint, and is expected to eventually
  become a hard error.
- [Only add codegen backend to dep info if -Zbinary-dep-depinfo is used](https://github.com/rust-lang/rust/pull/93969/)
- [Reject `#[thread_local]` attribute on non-static items](https://github.com/rust-lang/rust/pull/95006/)
- [Add tier 3 `aarch64-pc-windows-gnullvm` and `x86_64-pc-windows-gnullvm` targets\*](https://github.com/rust-lang/rust/pull/94872/)
- [Implement a lint to warn about unused macro rules](https://github.com/rust-lang/rust/pull/96150/)
- [Promote `x86_64-unknown-none` target to Tier 2\*](https://github.com/rust-lang/rust/pull/95705/)

\* Refer to Rust's [platform support page](../../compiler/platform-support/target-lists/what-the-tiers-mean.md) for more
   information on Rust's tiered platform support.

## Libraries

- [Windows: Use a pipe relay for chaining pipes](https://github.com/rust-lang/rust/pull/95841/)
- [Replace Linux Mutex and Condvar with futex based ones.](https://github.com/rust-lang/rust/pull/95035/)
- [Replace RwLock by a futex based one on Linux](https://github.com/rust-lang/rust/pull/95801/)
- [std: directly use pthread in UNIX parker implementation](https://github.com/rust-lang/rust/pull/96393/)

## Stabilized APIs

- [`bool::then_some`](../../core/primitive-types/bool-type/then-and-then-some.md#then_some)
- [`f32::total_cmp`](../../core/primitive-types/float-types/comparison-and-clamping/total-cmp.md)
- [`f64::total_cmp`](../../core/primitive-types/float-types/comparison-and-clamping/total-cmp.md)
- [`Stdin::lines`](../../std/io/stdin-struct/lines.md)
- [`windows::CommandExt::raw_arg`](../../std/os/windows/process/command-ext-trait/arguments-raw-arg-and-force-quotes.md#raw_arg)
- [`impl<T: Default> Default for AssertUnwindSafe<T>`](../../core/panic/assert-unwind-safe-struct.md)
- [`From<Rc<str>> for Rc<[u8]>`](../../alloc/rc/rc-struct/rc-struct.md)
- [`From<Arc<str>> for Arc<[u8]>`](../../alloc/sync/arc-struct/arc-struct.md)
- [`FusedIterator for EncodeWide`](../../std/os/windows/ffi/os-str-ext-trait-and-encode-wide.md)
- [RDM intrinsics on aarch64](https://github.com/rust-lang/stdarch/pull/1285)

## Clippy

- [Create clippy lint against unexpectedly late drop for temporaries in match scrutinee expressions](https://github.com/rust-lang/rust/pull/94206/)

## Cargo

- Added the `cargo add` command for adding dependencies to `Cargo.toml` from
  the command-line.
  [docs](../../cargo/cargo-commands/manifest-commands/cargo-add/cargo-add-description.md)
- Package ID specs now support `name@version` syntax in addition to the
  previous `name:version` to align with the behavior in `cargo add` and other
  tools. `cargo install` and `cargo yank` also now support this syntax so the
  version does not need to passed as a separate flag.
- The `git` and `registry` directories in Cargo's home directory (usually
  `~/.cargo`) are now marked as cache directories so that they are not
  included in backups or content indexing (on Windows).
- Added automatic `@` argfile support, which will use "response files" if the
  command-line to `rustc` exceeds the operating system's limit.

## Compatibility Notes

- `cargo test` now passes `--target` to `rustdoc` if the specified target is
  the same as the host target.
  [#10594](https://github.com/rust-lang/cargo/pull/10594)
- [rustdoc: doctests are now run on unexported `macro_rules!` macros, matching other private items](https://github.com/rust-lang/rust/pull/96630/)
- [rustdoc: Remove .woff font files](https://github.com/rust-lang/rust/pull/96279/)
- [Enforce Copy bounds for repeat elements while considering lifetimes](https://github.com/rust-lang/rust/pull/95819/)
- [Windows: Fix potential unsoundness by aborting if `File` reads or writes cannot
  complete synchronously](https://github.com/rust-lang/rust/pull/95469/).

## Internal Changes

- [Unify ReentrantMutex implementations across all platforms](https://github.com/rust-lang/rust/pull/96042/)

These changes provide no direct user facing benefits, but represent significant
improvements to the internals and overall performance of rustc
and related tools.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
