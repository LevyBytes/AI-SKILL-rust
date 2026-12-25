# Rust 1.61.0 (2022-05-19)

## Language

- [`const fn` signatures can now include generic trait bounds](https://github.com/rust-lang/rust/pull/93827/)
- [`const fn` signatures can now use `impl Trait` in argument and return position](https://github.com/rust-lang/rust/pull/93827/)
- [Function pointers can now be created, cast, and passed around in a `const fn`](https://github.com/rust-lang/rust/pull/93827/)
- [Recursive calls can now set the value of a function's opaque `impl Trait` return type](https://github.com/rust-lang/rust/pull/94081/)

## Compiler

- [Linking modifier syntax in `#[link]` attributes and on the command line, as well as the `whole-archive` modifier specifically, are now supported](https://github.com/rust-lang/rust/pull/93901/)
- [The `char` type is now described as UTF-32 in debuginfo](https://github.com/rust-lang/rust/pull/89887/)
- The [`#[target_feature]`](../../language/attributes/code-generation/target-features/the-target-feature-attribute.md#the-target_feature-attribute) attribute [can now be used with aarch64 features](https://github.com/rust-lang/rust/pull/90621/)
- X86 [`#[target_feature = "adx"]` is now stable](https://github.com/rust-lang/rust/pull/93745/)

## Libraries

- [`ManuallyDrop<T>` is now documented to have the same layout as `T`](https://github.com/rust-lang/rust/pull/88375/)
- [`#[ignore = "…"]` messages are printed when running tests](https://github.com/rust-lang/rust/pull/92714/)
- [Consistently show absent stdio handles on Windows as NULL handles](https://github.com/rust-lang/rust/pull/93263/)
- [Make `std::io::stdio::lock()` return `'static` handles.](https://github.com/rust-lang/rust/pull/93965/) Previously, the creation of locked handles to stdin/stdout/stderr would borrow the handles being locked, which prevented writing `let out = std::io::stdout().lock();` because `out` would outlive the return value of `stdout()`. Such code now works, eliminating a common pitfall that affected many Rust users.
- [`Vec::from_raw_parts` is now less restrictive about its inputs](https://github.com/rust-lang/rust/pull/95016/)
- [`std::thread::available_parallelism` now takes cgroup quotas into account.](https://github.com/rust-lang/rust/pull/92697/) Since `available_parallelism` is often used to create a thread pool for parallel computation, which may be CPU-bound for performance, `available_parallelism` will return a value consistent with the ability to use that many threads continuously, if possible. For instance, in a container with 8 virtual CPUs but quotas only allowing for 50% usage, `available_parallelism` will return 4.

## Stabilized APIs

- [`Pin::static_mut`](../../core/primitive-types/reference-type/static-ref-and-static-mut-on-pin.md#static_mut)
- [`Pin::static_ref`](../../core/primitive-types/reference-type/static-ref-and-static-mut-on-pin.md#static_ref)
- [`Vec::retain_mut`](../../alloc/vec/vec-struct/removing-elements/retain-and-retain-mut.md#retain_mut)
- [`VecDeque::retain_mut`](../../alloc/collections/vec-deque/vec-deque-struct/removing-elements/retain-and-retain-mut.md#retain_mut)
- [`Write` for `Cursor<[u8; N]>`](../../core/io/cursor-struct/cursor-struct.md)
- [`std::os::unix::net::SocketAddr::from_pathname`](../../std/os/unix/net/socket-addr-struct/from-pathname-and-as-pathname.md#from_pathname)
- [`std::process::ExitCode`](../../std/process/exit-code-struct/exit-code-struct.md) and [`std::process::Termination`](../../std/process/termination-trait.md). The stabilization of these two APIs now makes it possible for programs to return errors from `main` with custom exit codes.
- [`std::thread::JoinHandle::is_finished`](../../std/thread/join-handle-struct/join-and-is-finished.md#is_finished)

These APIs are now usable in const contexts:

- [`<*const T>::offset` and `<*mut T>::offset`](../../core/primitive-types/pointer-type/arithmetic/offset-and-byte-offset-on-const-pointers.md#offset)
- [`<*const T>::wrapping_offset` and `<*mut T>::wrapping_offset`](../../core/primitive-types/pointer-type/arithmetic/wrapping-offset-and-wrapping-byte-offset-on-const.md#wrapping_offset)
- [`<*const T>::add` and `<*mut T>::add`](../../core/primitive-types/pointer-type/arithmetic/add-and-byte-add-on-const-pointers.md#add)
- [`<*const T>::sub` and `<*mut T>::sub`](../../core/primitive-types/pointer-type/arithmetic/sub-and-byte-sub-on-const-pointers.md#sub)
- [`<*const T>::wrapping_add` and `<*mut T>::wrapping_add`](../../core/primitive-types/pointer-type/arithmetic/wrapping-add-and-wrapping-byte-add-on-const.md#wrapping_add)
- [`<*const T>::wrapping_sub` and `<*mut T>::wrapping_sub`](../../core/primitive-types/pointer-type/arithmetic/wrapping-sub-and-wrapping-byte-sub-on-const.md#wrapping_sub)
- [`<[T]>::as_mut_ptr`](../../core/primitive-types/slice-type/views-and-pointers/as-ptr-and-as-mut-ptr.md#as_mut_ptr)
- [`<[T]>::as_ptr_range`](../../core/primitive-types/slice-type/views-and-pointers/as-ptr-range-and-as-mut-ptr-range.md#as_ptr_range)
- [`<[T]>::as_mut_ptr_range`](../../core/primitive-types/slice-type/views-and-pointers/as-ptr-range-and-as-mut-ptr-range.md#as_mut_ptr_range)

## Cargo

No feature changes, but see compatibility notes.

## Compatibility Notes

- Previously native static libraries were linked as `whole-archive` in some cases, but now rustc tries not to use `whole-archive` unless explicitly requested. This [change](https://github.com/rust-lang/rust/pull/93901/) may result in linking errors in some cases. To fix such errors, native libraries linked from the command line, build scripts, or [`#[link]` attributes](../../language/items/external-blocks/the-link-attribute.md#the-link-attribute) need to
  - (more common) either be reordered to respect dependencies between them (if `a` depends on `b` then `a` should go first and `b` second)
  - (less common) or be updated to use the [`+whole-archive`](../../compiler/command-line-arguments/link-native-library.md#linking-modifiers-whole-archive) modifier.
- [Catching a second unwind from FFI code while cleaning up from a Rust panic now causes the process to abort](https://github.com/rust-lang/rust/pull/92911/)
- [Proc macros no longer see `ident` matchers wrapped in groups](https://github.com/rust-lang/rust/pull/92472/)
- [The number of `#` in `r#` raw string literals is now required to be less than 256](https://github.com/rust-lang/rust/pull/95251/)
- [When checking that a dyn type satisfies a trait bound, supertrait bounds are now enforced](https://github.com/rust-lang/rust/pull/92285/)
- [`cargo vendor` now only accepts one value for each `--sync` flag](https://github.com/rust-lang/cargo/pull/10448/)
- [`cfg` predicates in `all()` and `any()` are always evaluated to detect errors, instead of short-circuiting.](https://github.com/rust-lang/rust/pull/94295/) The compatibility considerations here arise in nightly-only code that used the short-circuiting behavior of `all` to write something like `cfg(all(feature = "nightly", syntax-requiring-nightly))`, which will now fail to compile. Instead, use either `cfg_attr(feature = "nightly", ...)` or nested uses of `cfg`.
- [bootstrap: static-libstdcpp is now enabled by default, and can now be disabled when llvm-tools is enabled](https://github.com/rust-lang/rust/pull/94832/)

## Internal Changes

These changes provide no direct user facing benefits, but represent significant
improvements to the internals and overall performance of rustc
and related tools.

- [debuginfo: Refactor debuginfo generation for types](https://github.com/rust-lang/rust/pull/94261/)
- [Remove the everybody loops pass](https://github.com/rust-lang/rust/pull/93913/)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
