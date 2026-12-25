# Getting Clippy's code, and what the basics cover

## Basics for hacking on Clippy

This document explains the basics for hacking on Clippy. Besides others, this
includes how to build and test Clippy. For a more in depth description on the
codebase take a look at [Adding Lints](../adding-lints/steps-for-a-new-lint.md) or [Common Tools](../common-tools/overview-and-compiler-guide-links.md).

- [Basics for hacking on Clippy](#basics-for-hacking-on-clippy)
  - [Get the Code](#get-the-code)
  - [Building and Testing](building-and-testing.md)
  - [`cargo dev`](cargo-dev-commands.md)
  - [lintcheck](lintcheck.md)
  - [PR](opening-a-pull-request.md#on-prs)
  - [Common Abbreviations](common-abbreviations.md#common-abbreviations)
  - [Install from source](install-from-source.md#install-from-source)

## Get the Code

First, make sure you have checked out the latest version of Clippy. If this is
your first time working on Clippy, create a fork of the repository and clone it
afterwards with the following command:

```bash
git clone git@github.com:<your-username>/rust-clippy
```

If you've already cloned Clippy in the past, update it to the latest version:

```bash
# If the upstream remote has not been added yet
git remote add upstream https://github.com/rust-lang/rust-clippy
# upstream has to be the remote of the rust-lang/rust-clippy repo
git fetch upstream
# make sure that you are on the master branch
git checkout master
# rebase your master branch on the upstream master
git rebase upstream/master
# push to the master branch of your fork
git push
```

Source: [`basics`](https://doc.rust-lang.org/1.100.1/clippy/development/basics.html).
