# Josh subtrees: synchronizing with `rustc-josh-sync`

## Josh subtrees

The [josh](https://josh-project.github.io/josh/intro.html) tool is an alternative to git subtrees, which manages git history in a different way and scales better to larger repositories.
Specific tooling is required to work with josh.
We provide a helper [`rustc-josh-sync`](https://github.com/rust-lang/josh-sync) tool to help with the synchronization, described [below](#synchronizing-a-josh-subtree).

## Synchronizing a Josh subtree

We use a dedicated tool called [`rustc-josh-sync`](https://github.com/rust-lang/josh-sync) for performing Josh subtree updates.
The commands below can be used for all our Josh subtrees, although note that `miri`
requires you to perform some [additional steps](https://github.com/rust-lang/miri/blob/master/CONTRIBUTING.md#advanced-topic-syncing-with-the-rustc-repo) during pulls.

You can install the tool using the following command:

```
cargo install --locked --git https://github.com/rust-lang/josh-sync
```

Both pulls (synchronize changes from rust-lang/rust into the subtree) and pushes (synchronize
changes from the subtree to rust-lang/rust) are performed from the subtree repository (so first
switch to its repository checkout directory in your terminal).

### Performing pull

1. Checkout a new branch that will be used to create a PR into the subtree
2. Run the pull command
    ```
    rustc-josh-sync pull
    ```
3. Push the branch to your fork and create a PR into the subtree repository
    - If you have `gh` CLI installed, `rustc-josh-sync` can create the PR for you.

### Performing push

> NOTE:
> Before you proceed, look at some guidance related to Git [on josh-sync README](https://github.com/rust-lang/josh-sync#git-peculiarities).

1. Run the push command to create a branch named `<branch-name>` in a `rustc` fork under the `<gh-username>` account
    ```
    rustc-josh-sync push <branch-name> <gh-username>
    ```
2. Create a PR from `<branch-name>` into `rust-lang/rust`

## Creating a new Josh subtree dependency

If you want to migrate a repository dependency from `git subtree` or `git submodule` to josh, you can check out [this guide](https://hackmd.io/7pOuxnkdQDaL1Y1FQr65xg).

Source: [`external-repos`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/external-repos.md#josh-subtrees).
