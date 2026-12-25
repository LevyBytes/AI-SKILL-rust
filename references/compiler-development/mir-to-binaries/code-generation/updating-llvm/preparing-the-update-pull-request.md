# Preparing the LLVM update pull request

1. LLVM announces that its latest release version has branched.
   This will show up as a branch in the [llvm/llvm-project repository](https://github.com/llvm/llvm-project),
   typically named `release/$N.x`,
   where `$N` is the version of LLVM that's being released.

1. Create a new branch in the [rust-lang/llvm-project repository](https://github.com/rust-lang/llvm-project)
   from this `release/$N.x` branch,
   and name it `rustc/a.b-yyyy-mm-dd`,
   where `a.b` is the current version number of LLVM in-tree at the time of the branch,
   and the remaining part is the current date.

1. Apply Rust-specific patches to the llvm-project repository.
   All features and bugfixes are upstream,
   but there's often some weird build-related patches that don't make sense to upstream.
   These patches are typically the latest patches in the
   rust-lang/llvm-project branch that rustc is currently using.

1. Build the new LLVM in the `rust` repository.
   To do this,
   you'll want to update the `src/llvm-project` repository to your branch,
   and the revision you've created.
   It's also typically a good idea to update `.gitmodules` with the new
   branch name of the LLVM submodule.
   Make sure you've committed changes to
   `src/llvm-project` to ensure submodule updates aren't reverted.
   Some commands you should execute are:

   * `./x build src/llvm-project` - test that LLVM still builds
   * `./x build` - build the rest of rustc

   You'll likely need to update [`llvm-wrapper/*.cpp`](https://github.com/rust-lang/rust/tree/HEAD/compiler/rustc_llvm/llvm-wrapper)
   to compile with updated LLVM bindings.
   Note that you should use `#ifdef` and such to ensure
   that the bindings still compile on older LLVM versions.

   Note that `profile = "compiler"` and other defaults set by `./x setup`
   download LLVM from CI instead of building it from source.
   You should disable this temporarily to make sure your changes are being used.
   This is done by having the following setting in `bootstrap.toml`:

   ```toml
   llvm.download-ci-llvm = false
   ```

1. Test for regressions across other platforms.
   LLVM often has at least one bug
   for non-tier-1 architectures, so it's good to do some more testing before
   sending this to bors!
   If you're low on resources you can send the PR as-is
   now to bors, though, and it'll get tested anyway.

   Ideally, build LLVM and test it on a few platforms:

   * Linux
   * macOS
   * Windows

   Afterwards, run some docker containers that CI also does:

   * `./src/ci/docker/run.sh wasm32`
   * `./src/ci/docker/run.sh arm-android`
   * `./src/ci/docker/run.sh dist-various-1`
   * `./src/ci/docker/run.sh dist-various-2`
   * `./src/ci/docker/run.sh armhf-gnu`

1. Prepare a PR to `rust-lang/rust`.
   Work with maintainers of
   `rust-lang/llvm-project` to get your commit in a branch of that repository,
   and then you can send a PR to `rust-lang/rust`.
   You'll change at least
   `src/llvm-project` and will likely also change [`llvm-wrapper`](https://github.com/rust-lang/rust/tree/HEAD/compiler/rustc_llvm/llvm-wrapper) as well.

   
   > For prior art, here are some previous LLVM updates:
   > - [LLVM 17](https://github.com/rust-lang/rust/pull/115959)
   > - [LLVM 18](https://github.com/rust-lang/rust/pull/120055)
   > - [LLVM 19](https://github.com/rust-lang/rust/pull/127513)
   > - [LLVM 20](https://github.com/rust-lang/rust/pull/135763)
   > - [LLVM 21](https://github.com/rust-lang/rust/pull/143684)
   > - [LLVM 22](https://github.com/rust-lang/rust/pull/150722)

   Note that sometimes it's easiest to land [`llvm-wrapper`](https://github.com/rust-lang/rust/tree/HEAD/compiler/rustc_llvm/llvm-wrapper) compatibility as a PR
   before actually updating `src/llvm-project`.
   This way,
   while you're working through LLVM issues,
   others interested in trying out the new LLVM can benefit from work you've done
   to update the C++ bindings.

1. Over the next few months,
   LLVM will continually push commits to its `release/a.b` branch.
   We will often want to have those bug fixes as well.
   The merge process for that is to use `git merge` itself to merge LLVM's
   `release/a.b` branch with the branch created in step 2.
   This is typically done multiple times when necessary while LLVM's release branch is baking.

Source: [`updating-llvm`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/backend/updating-llvm.md#new-llvm-release-updates).
