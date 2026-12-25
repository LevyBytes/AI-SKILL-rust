# Unstable compiler flags: sanitizers, mitigations and runtime checks

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Flag | What it does | Tracking issue |
| --- | --- | --- |
| `-Z allow-partial-mitigations` | Allow mitigations not enabled for all dependency crates (comma separated list) | none |
| `-Z contract-checks` | emit runtime checks for contract pre- and post-conditions (default: no) | none |
| `-Z deny-partial-mitigations` | Deny mitigations not enabled for all dependency crates (comma separated list) | none |
| `-Z ehcont-guard` | generate Windows EHCont Guard tables | none |
| `-Z extra-const-ub-checks` | turns on more checks to detect const UB, which can be slow (default: no) | none |
| `-Z mir-preserve-ub` | keep place mention statements and reads in trivial SwitchInt terminators, which are interpreted e.g., by miri; implies -Zmir-opt-level=0 (default: no) | none |
| `-Z packed-stack` | use packed stack frames (s390x only) (default: no) | none |
| `-Z panic-abort-tests` | support compiling tests with panic=abort (default: no) | none |
| `-Z panic-in-drop` | panic strategy for panics in drops | none |
| `-Z pointer-authentication` | A comma-separated list of pointer authentication options, each prefixed with `+` (enable) or `-` (disable). Available options: `aarch64-jump-table-hardening` - enable hardened lowering for jump-table dispatch `auth-traps` - trap immediately on pointer authentication failure `calls` - enable signing and authentication of all indirect calls `elf-got` - enable authentication of pointers from GOT (ELF only) `function-pointer-type-discrimination` - enable type discrimination on C function pointers `indirect-gotos` - enable signing and authentication of indirect goto targets `init-fini` - enable signing of function pointers in init/fini arrays `init-fini-address-discrimination` - enable address discrimination in init/fini arrays `intrinsics` - pointer authentication intrinsics `return-addresses` - enable signing and authentication of return addresses `typeinfo-vt-ptr-discrimination - incorporate type and address discrimination in authenticated vtable pointers for std::type_info `vt-ptr-addr-discrimination - incorporate address discrimination in authenticated vtable pointers `vt-ptr-type-discrimination - incorporate type discrimination in authenticated vtable pointers Example: `-Zpointer-authentication=+calls,-init-fini`. | none |
| `-Z retpoline` | enables retpoline-indirect-branches and retpoline-indirect-calls target features (default: no) | none |
| `-Z retpoline-external-thunk` | enables retpoline-external-thunk, retpoline-indirect-branches and retpoline-indirect-calls target features (default: no) | none |
| `-Z sanitizer-cfi-canonical-jump-tables` | enable canonical jump tables (default: yes) | none |
| `-Z sanitizer-cfi-generalize-pointers` | enable generalizing pointer types (default: no) | none |
| `-Z sanitizer-cfi-normalize-integers` | enable normalizing integer types (default: no) | none |
| `-Z sanitizer-cfi-recover` | enable CFI recovery (default: no) | none |
| `-Z sanitizer-dataflow-abilist` | additional ABI list files that control how shadow parameters are passed (comma separated) | none |
| `-Z sanitizer-ignorelist` | list of files providing ignorelists for sanitizers | none |
| `-Z sanitizer-kcfi-arity` | enable KCFI arity indicator (default: no) | none |
| `-Z sanitizer-memory-track-origins` | enable origins tracking in MemorySanitizer | none |
| `-Z sanitizer-recover` | enable recovery for selected sanitizers | none |
| `-Z stack-protector` | control stack smash protection strategy (`rustc --print stack-protector-strategies` for details) | none |
| `-Z strict-init-checks` | control if mem::uninitialized and mem::zeroed panic on more UB | none |
| `-Z trap-unreachable` | generate trap instructions for unreachable intrinsics (default: use target setting, usually yes) | none |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags.html), generated from source.
