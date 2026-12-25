# Patching crates such as `libc` and `cc`

You may need to make changes to crates that the compiler depends on,
such as [`libc`](https://crates.io/crates/libc) or [`cc`](https://crates.io/crates/cc).
If so, you can use Cargo's [`[patch]`](../../../cargo/cargo-reference/specifying-dependencies/overriding-dependencies/patch-section.md#the-patch-section) ability.
For example, if you want to use an unreleased version of `libc`, you can add it to the top-level
`Cargo.toml` file:

```diff
diff --git a/Cargo.toml b/Cargo.toml
index 1e83f05e0ca..4d0172071c1 100644
--- a/Cargo.toml
+++ b/Cargo.toml
@@ -113,6 +113,8 @@ cargo-util = { path = "src/tools/cargo/crates/cargo-util" }
 [patch.crates-io]
+libc = { git = "https://github.com/rust-lang/libc", rev = "0bf7ce340699dcbacabdf5f16a242d2219a49ee0" }

 # See comments in `src/tools/rustc-workspace-hack/README.md` for what's going on
 # here
 rustc-workspace-hack = { path = 'src/tools/rustc-workspace-hack' }
```

After this, run `cargo update -p libc` to update the lockfiles.

Beware that if you patch to a local `path` dependency, this will enable
warnings for that dependency.
Some dependencies are not warning-free, and due
to the `rust.deny-warnings` setting in `bootstrap.toml`, the build may suddenly start to fail.
To work around warnings, you may want to:

- Modify the dependency to remove the warnings
- Or for local development purposes, suppress the warnings by setting `rust.deny-warnings = false` in bootstrap.toml.

Source: [`new-target`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/building/new-target.md#patching-crates).
