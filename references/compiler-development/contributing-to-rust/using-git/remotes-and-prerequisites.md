# Using Git: prerequisites and the `origin` and `upstream` remotes

## Using Git

The Rust project uses [Git](https://git-scm.com) to manage its source code.
In order to contribute, you'll need some familiarity with its features so that your changes
can be incorporated into the compiler.

The goal of this page is to cover some of the more common questions and
problems new contributors face.
Although some Git basics will be covered here,
if you find that this is still a little too fast for you, it might make sense
to first read some introductions to Git, such as the Beginner and Getting
started sections of [this tutorial from Atlassian](https://www.atlassian.com/git/tutorials/what-is-version-control).
GitHub also provides [documentation](https://docs.github.com/en/get-started/quickstart/set-up-git) and [guides](https://guides.github.com/introduction/git-handbook/) for beginners, or you can consult the
more in depth [book from Git](https://git-scm.com/book/en/v2/).

This guide is incomplete.
If you run into trouble with git that this page doesn't help with,
please [open an issue](https://github.com/rust-lang/rustc-dev-guide/issues/new) so we can document how to fix it.

## Prerequisites

We'll assume that you've installed Git, forked [rust-lang/rust](https://github.com/rust-lang/rust), and cloned the
forked repo to your PC.
We'll use the command line interface to interact
with Git; there are also a number of GUIs and IDE integrations that can
generally do the same things.

If you've cloned your fork, then you will be able to reference it with `origin` in your local repo.
It may be helpful to also set up a remote for the official rust-lang/rust repo via

```console
git remote add upstream https://github.com/rust-lang/rust.git
```

if you're using HTTPS, or

```console
git remote add upstream git@github.com:rust-lang/rust.git
```

if you're using SSH.

**NOTE:** This page is dedicated to workflows for `rust-lang/rust`, but will likely be
useful when contributing to other repositories in the Rust project.

Source: [`git`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/git.md).
