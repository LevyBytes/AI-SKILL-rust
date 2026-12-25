# `aarch64-unknown-linux-pauthtest`: Testing

This target can be tested as normal with `x.py`.
The following categories are supported (all present in tree):

* Assembly tests
  * pauth-basic.rs
* LLVM IR/codegen tests
  * pauth-extern-c.rs
  * pauth-extern-c-direct-indirect-call.rs
  * pauth-extern-weak-global.rs
  * pauth-init-fini.rs
  * pauth-attr-special-funcs.rs
* End-to-end execution tests
  * Rust-driven quicksort (pauth-quicksort-rust-driver)
  * C-driven quicksort (pauth-quicksort-c-driver)
* UI error/warning reporting
  * crt-static-pauthtest.rs
  * pauth-static-link-warning
  * enable_pointer_authentication_validation.rs
  * invalid_target_pointer_authentication.rs
  * type_discrimination_not_supported_pointer_authentication.rs
  * incompatible_pauth.rs
* Unit tests for siphash function:
  * compiler/rustc_middle/src/ptrauth/llvm_siphash/tests.rs

All tests from `assembly-llvm`, `codegen-llvm`, `codegen-units`, `coverage`,
`crashes`, `incremental`, `library`, `mir-opt`, `run-make`, `rust_middle`, `ui`
and `ui-fulldeps` subsets are expected to pass.

Command to run all passing tests (with tests added by this target explicitly
named for convenience):

```sh
x.py test --target aarch64-unknown-linux-pauthtest --force-rerun assembly-llvm \
  codegen-llvm codegen-units coverage crashes incremental library mir-opt \
  run-make rust_middle ui ui-fulldeps \
  tests/assembly-llvm/pauth-basic.rs \
  tests/codegen-llvm/pauth/pauth-attr-cli-flags.rs \
  tests/codegen-llvm/pauth/pauth-attr-special-funcs.rs \
  tests/codegen-llvm/pauth/pauth-extern-c.rs \
  tests/codegen-llvm/pauth/pauth-extern-c-direct-indirect-call.rs \
  tests/codegen-llvm/pauth/pauth-extern-weak-global.rs \
  tests/codegen-llvm/pauth/pauth-init-fini.rs \
  tests/run-make/pauth-quicksort-rust-driver \
  tests/run-make/pauth-quicksort-c-driver \
  tests/run-make/pauth-static-link-warning \
  tests/ui/statics/crt-static-pauthtest.rs \
  tests/ui/pointer_authentication/enable_pointer_authentication_validation.rs \
  tests/ui/pointer_authentication/invalid_target_pointer_authentication.rs \
  tests/ui/pointer_authentication/type_discrimination_not_supported_pointer_authentication.rs \
  tests/ui/target_modifiers/incompatible_pauth.rs
```

Source: [`aarch64-unknown-linux-pauthtest`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/aarch64-unknown-linux-pauthtest.html#testing).
