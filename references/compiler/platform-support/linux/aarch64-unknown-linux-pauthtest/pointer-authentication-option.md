# `aarch64-unknown-linux-pauthtest`: Controlling pointer authentication features

Pointer authentication behavior for this target can be configured using the
`-Zpointer-authentication` compiler option. The option accepts a comma-separated
list of values, each of the form `+<name>` - to enable, or `-<name>` - to
disable a feature, where `<name>` is one of:

* `aarch64-jump-table-hardening` - enable hardened lowering for jump-table
  dispatch
* `auth-traps` - trap immediately on pointer authentication failure
* `calls` - enable signing and authentication of indirect calls
* `elf-got` - enable authentication of pointers loaded from the ELF GOT
* `function-pointer-type-discrimination` - enable type discrimination for C
  function pointers
* `indirect-gotos` - enable signing and authentication of indirect goto targets
* `init-fini` - enable signing of function pointers stored in init/fini arrays
* `init-fini-address-discrimination` - enable address discrimination for
  init/fini array entries
* `intrinsics` - enable pointer authentication intrinsics
* `return-addresses` - enable signing and authentication of return addresses
* `typeinfo-vt-ptr-discrimination` - enable type/address discrimination for
  authenticated `std::type_info` virtual table pointers
* `vt-ptr-addr-discrimination` - enable address discrimination for authenticated
  virtual table pointers
* `vt-ptr-type-discrimination` - enable type discrimination for authenticated
  virtual table pointers
For example:
`-Zpointer-authentication=+calls,+return-addresses,-init-fini`.

Not all options are currently meaningful for Rust code itself. In particular,
the virtual table related ones: `typeinfo-vt-ptr-discrimination`,
`vt-ptr-addr-discrimination`, `vt-ptr-type-discrimination` exist primarily for
interoperability with C++ code and compatibility with the AArch64 Pointer
Authentication ELF ABI. Rust does not implement C++ virtual dispatch semantics,
authenticated C++ member function pointers, or authenticated virtual table
pointers.

Similarly, `function-pointer-type-discrimination` is recognized for ABI
compatibility purposes, but full support is not yet implemented in Rust.

Even when these features do not directly affect generated Rust code, they still
contribute to the emitted PAuth ABI metadata through the LLVM module flags:
`aarch64-elf-pauthabi-platform`, `aarch64-elf-pauthabi-version`. These flags are
emitted to communicate pointer authentication ABI requirements to the linker and
other toolchain components. The ABI version value is computed from the enabled
pointer authentication features according to the AArch64 ELF PAuth ABI
specification. The bit layout matches LLVM/Clang definitions.

## Option semantics and compatibility

The `-Zpointer-authentication` option is a [target
modifier](https://rust-lang.github.io/rfcs/3716-target-modifiers.html). Target
modifiers are compiler options that affect the ABI, making it unsafe to link
together Rust crates built with different values. The selected pointer
authentication configuration becomes part of a crate's compilation
configuration, and `rustc` verifies that all crates in the dependency graph
agree on its value. If an incompatibility is detected, compilation is rejected
with an ABI mismatch error before invoking the linker, providing a clear
diagnostic. See `tests/ui/target_modifiers/incompatible_pauth.rs` for a sample
use case.

The order of options is not significant. The compiler canonicalizes the
specified feature set before recording it, so the following are equivalent:

```text
-Zpointer-authentication=+calls,+init-fini
-Zpointer-authentication=+init-fini,+calls
```

If the same option is specified multiple times, the last occurrence takes
precedence, matching Clang's behavior. For example, the following would leave
`init-fini` disable:

```text
-Zpointer-authentication=+init-fini,-init-fini
```

Source: [`aarch64-unknown-linux-pauthtest`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/aarch64-unknown-linux-pauthtest.html#controlling-pointer-authentication-features).
