# `-Z regparm`, `-Z reg-struct-return`, `-Z wasm-c-abi` and `-Z tls-model`

## `regparm`

The tracking issue for this feature is: https://github.com/rust-lang/rust/issues/131749.

Option -Zregparm=N causes the compiler to pass N arguments
in registers EAX, EDX, and ECX instead of on the stack for "C", "cdecl", and "stdcall" fn.
It is UNSOUND to link together crates that use different values for this flag.
It is only supported on `x86`.

It is equivalent to [Clang](https://clang.llvm.org/docs/ClangCommandLineReference.html#cmdoption-clang-mregparm)'s and [GCC](https://gcc.gnu.org/onlinedocs/gcc/x86-Function-Attributes.html#index-regparm-function-attribute_002c-x86)'s `-mregparm`.

Supported values for this option are 0-3.

Implementation details:
For eligible arguments, llvm `inreg` attribute is set.

## `reg-struct-return`

The tracking issue for this feature is: https://github.com/rust-lang/rust/issues/116973.

Option -Zreg-struct-return causes the compiler to return small structs in registers
instead of on the stack for extern "C"-like functions.
It is UNSOUND to link together crates that use different values for this flag.
It is only supported on `x86`.

It is equivalent to [Clang](https://clang.llvm.org/docs/ClangCommandLineReference.html#cmdoption-clang-freg-struct-return)'s and [GCC](https://gcc.gnu.org/onlinedocs/gcc/Code-Gen-Options.html#index-freg-struct-return)'s `-freg-struct-return`.

## `wasm-c-abi`

This option controls whether Rust uses the spec-compliant C ABI when compiling
for the `wasm32-unknown-unknown` target.

This makes it possible to be ABI-compatible with all other spec-compliant Wasm targets
like `wasm32-wasip1`.

This compiler flag is perma-unstable, as it will be enabled by default in the
future with no option to fall back to the old non-spec-compliant ABI.

## `tls_model`

The tracking issue for this feature is: None.

Option `-Z tls-model` controls [TLS model](https://www.akkadia.org/drepper/tls.pdf) used to
generate code for accessing `#[thread_local]` `static` items.

Supported values for this option are:

- `global-dynamic` - General Dynamic TLS Model (alternatively called Global Dynamic) is the most
general option usable in all circumstances, even if the TLS data is defined in a shared library
loaded at runtime and is accessed from code outside of that library.
This is the default for most targets.
- `local-dynamic` - model usable if the TLS data is only accessed from the shared library or
executable it is defined in. The TLS data may be in a library loaded after startup (via `dlopen`).
- `initial-exec` - model usable if the TLS data is defined in the executable or in a shared library
loaded at program startup.
The TLS data must not be in a library loaded after startup (via `dlopen`).
- `local-exec` - model usable only if the TLS data is defined directly in the executable,
but not in a shared library, and is accessed only from that executable.
- `emulated` - Uses thread-specific data keys to implement emulated TLS.
It is like using a general-dynamic TLS model for all modes.

`rustc` and LLVM may use a more optimized model than specified if they know that we are producing
an executable rather than a library, or that the `static` item is private enough.

Source: [`regparm`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/regparm.html), [`reg-struct-return`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/reg-struct-return.html), [`wasm-c-abi`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/wasm-c-abi.html), [`tls-model`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/tls-model.html).
