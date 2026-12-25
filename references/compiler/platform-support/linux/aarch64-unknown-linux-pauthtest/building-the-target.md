# `aarch64-unknown-linux-pauthtest`: Building the target

Introduction of `aarch64-unknown-linux-pauthtest` target needs to be propagated
to various crates/repos, so that they can correctly recognise and handle it.
Specifically:

* `cc-rs`: https://github.com/jchlanda/cc-rs/tree/jakub/cc-v1.2.28-pauthtest
* `libc`: https://github.com/jchlanda/libc/tree/jakub/0.2.183-pauthtest
* `backtrace`: https://github.com/jchlanda/backtrace-rs/tree/jakub/backtrace-v0.3.76-pauthtest

The patched versions of `cc-rs` and `libc` will have to be registered through
`[patch.crates-io]` section of `Cargo.toml` files both in:
`<rust_root>/src/bootstrap/` and `<rust_root>/library/`. Check out `cc-rs` and
`libc` to `<rust_root>/patches` and update config files. See attached diff for
details:

```diff
diff --git a/library/Cargo.toml b/library/Cargo.toml
index e30e6240942..fb5a12f0065 100644
--- a/library/Cargo.toml
+++ b/library/Cargo.toml
@@ -59,3 +59,4 @@ rustflags = ["-Cpanic=abort"]
 rustc-std-workspace-core = { path = 'rustc-std-workspace-core' }
 rustc-std-workspace-alloc = { path = 'rustc-std-workspace-alloc' }
 rustc-std-workspace-std = { path = 'rustc-std-workspace-std' }
+libc = { path = '<rust_root>/patches/libc' }
diff --git a/src/bootstrap/Cargo.toml b/src/bootstrap/Cargo.toml
index e1725db60cf..46763cdf9a4 100644
--- a/src/bootstrap/Cargo.toml
+++ b/src/bootstrap/Cargo.toml
@@ -94,3 +94,6 @@ debug = 0
 [profile.dev.package]
 # Only use debuginfo=1 to further reduce compile times.
 bootstrap.debug = 1
+
+[patch.crates-io]
+cc = { path = '<rust_root>/patches/cc-rs' }
```

In contrast to `cc-rs` and `libc`, which are external crates resolved from
[crates.io](https://crates.io/) and can be overridden using `[patch.crates-io]`,
`backtrace` is included in the Rust repository as a git submodule under
`<rust_root>/library/backtrace`. At the time of writing, the necessary change
has not yet been committed there, which means an in-tree patch is currently
required. The patch:

```diff
diff --git a/src/backtrace/libunwind.rs b/src/backtrace/libunwind.rs
index 0564f2e..a8a0d1a 100644
--- a/src/backtrace/libunwind.rs
+++ b/src/backtrace/libunwind.rs
@@ -79,6 +79,18 @@ impl Frame {
         // clause, and if this is fixed that test in theory can be run on macOS!
         if cfg!(target_vendor = "apple") {
             self.ip()
+        } else if cfg!(target_abi = "pauthtest") {
+            // NOTE: ip here is an unsigned (raw) pointer, so we must not use
+            // uw::_Unwind_FindEnclosingFunction.
+            //
+            // Otherwise, in the pointer-authentication-enabled reference
+            // toolchain, libunwind would attempt to authenticate and re-sign
+            // values. Performing signing here is not safe: it could create a
+            // signing oracle, and more importantly it is incorrect under the
+            // expected signing schema.
+            // The schema requires the stack pointer (SP) as the discriminator.
+            // However, the SP available at this point would not match the SP
+            // at authentication/re-sign time, since
+            // _Unwind_FindEnclosingFunction constructs a new unwind context.
+            // The SP used here would therefore correspond to a different frame.
+            // As a result, we must return the raw value.
+            self.ip()
         } else {
             unsafe { uw::_Unwind_FindEnclosingFunction(self.ip()) }
         }
```

The target can be built by enabling it for a `rustc` build.

```toml
[build]
target = ["aarch64-unknown-linux-pauthtest"]
```

Specify the binaries used by the target.

```toml
[target.aarch64-unknown-linux-pauthtest]
cc = "<path_to>/aarch64-unknown-linux-pauthtest-clang"
ar = "<path_to>/llvm-ar"
ranlib = "<path_to>/llvm-ranlib"
linker = "<path_to>/aarch64-unknown-linux-pauthtest-clang"
```

Note that `cc` and `linker` must refer to the same binary (either Clang itself
or its wrapper). The bootstrap process will fail if they differ. On non-AArch64
systems, ensure that QEMU is installed and that `binfmt_misc` is correctly
configured so that foreign architecture binaries can be executed transparently.

Source: [`aarch64-unknown-linux-pauthtest`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/aarch64-unknown-linux-pauthtest.html#building-the-target).
