# Releasing a Clippy version: the steps and the `upstream` remote

## Release a new Clippy Version

> _NOTE:_ This document is probably only relevant to you, if you're a member of
> the Clippy team.

Clippy is released together with stable Rust releases. The dates for these
releases can be found at the [Rust Forge](https://forge.rust-lang.org/). This document explains the necessary
steps to create a Clippy release.

1. [Defining Remotes](#defining-remotes)
1. [Bump Version](bump-version.md#bump-version)
1. [Find the Clippy commit](updating-branches-and-tagging.md#find-the-clippy-commit)
1. [Update the `beta` branch](updating-branches-and-tagging.md#update-the-beta-branch)
1. [Update the `stable` branch](updating-branches-and-tagging.md#update-the-stable-branch)
1. [Tag the stable commit](updating-branches-and-tagging.md#tag-the-stable-commit)
1. [Update `CHANGELOG.md`](../changelog/release-day-date-lines.md#update-changelogmd)

## Defining Remotes

You may want to define the `upstream` remote of the Clippy project to simplify
the following steps. However, this is optional and you can replace `upstream`
with the full URL instead.

```bash
git remote add upstream git@github.com:rust-lang/rust-clippy
```

Source: [`release`](https://doc.rust-lang.org/1.100.1/clippy/development/infrastructure/release.html).
