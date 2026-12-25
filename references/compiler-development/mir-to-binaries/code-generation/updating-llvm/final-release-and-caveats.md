# New LLVM release updates: moving to the final release, and caveats

1. LLVM then announces the release of version `a.b`.

1. After LLVM's official release,
   we follow the process of creating a new branch on the rust-lang/llvm-project repository again,
   this time with a new date.
   It is only then that the PR to update Rust to use that version is merged.

   The commit history of `rust-lang/llvm-project`
   should look much cleaner as a `git rebase` is done,
   where just a few Rust-specific commits are stacked on top of stock LLVM's release branch.

## Caveats and gotchas

Ideally the above instructions are pretty smooth, but here's some caveats to
keep in mind while going through them:

* LLVM bugs are hard to find, don't hesitate to ask for help!
  Bisection is definitely your friend here
  (yes LLVM takes forever to build, yet bisection is still your friend).
  Note that you can make use of [Dev Desktops](https://forge.rust-lang.org/infra/docs/dev-desktop.html),
  which is an initiative to provide the contributors with remote access to powerful hardware.
* If you've got general questions, [wg-llvm](https://rust-lang.zulipchat.com/#narrow/stream/187780-t-compiler.2Fwg-llvm) can help you out.
* Creating branches is a privileged operation on GitHub, so you'll need someone
  with write access to create the branches for you most likely.

Source: [`updating-llvm`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/backend/updating-llvm.md#caveats-and-gotchas).
