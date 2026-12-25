# Choosing the pull requests to backport

## Backport Changes

Sometimes it is necessary to backport changes to the beta release of Clippy.
Backports in Clippy are rare and should be approved by the Clippy team. For
example, a backport is done, if a crucial ICE was fixed or a lint is broken to a
point, that it has to be disabled, before landing on stable.

> Note: If you think a PR should be backported you can label it with
> `beta-nominated`. This has to be done before the Thursday the week before the
> release.

## Filtering PRs to backport

First, find all labeled PRs using [this filter](https://github.com/rust-lang/rust-clippy/issues?q=label%3Abeta-nominated).

Next, look at each PR individually. There are a few things to check. Those need
some explanation and are quite subjective. Good judgement is required.

1. **Is the fix worth a backport?**

   This is really subjective. An ICE fix usually is. Moving a lint to a _lower_
   group (from warn- to allow-by-default) usually as well. An FP fix usually not
   (on its own). If a backport is done anyway, FP fixes might also be included.
   If the PR has a lot of changes, backports must be considered more carefully.

2. **Is the problem that was fixed by the PR already in `beta`?**

   It could be that the problem that was fixed by the PR hasn't made it to the
   `beta` branch of the Rust repo yet. If that's the case, and the fix is
   already synced to the Rust repo, the fix doesn't need to be backported, as it
   will hit stable together with the commit that introduced the problem. If the
   fix PR is not synced yet, the fix PR either needs to be "backported" to the
   Rust `master` branch or to `beta` in the next backport cycle.

3. **Make sure that the fix is on `master` before porting to `beta`**

   The fix must already be synced to the Rust `master` branch. Otherwise, the
   next `beta` will be missing this fix again. If it is not yet in `master` it
   should probably not be backported. If the backport is really important, do an
   out-of-cycle sync first. However, the out-of-cycle sync should be small,
   because the changes in that sync will get right into `beta`, without being
   tested in `nightly` first.

Source: [`backport`](https://doc.rust-lang.org/1.100.1/clippy/development/infrastructure/backport.html).
