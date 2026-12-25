# r+: approval, rollups and the merge queue

After someone has reviewed your pull request, they will leave an annotation
on the pull request with an `r+`.
It will look something like this:

```
@bors r+
```

This tells [@bors](https://github.com/rust-lang/bors), our lovable integration bot, that your pull request has been approved.
The PR then enters the [merge queue](https://bors.rust-lang.org/queue/rust), where [@bors](https://github.com/rust-lang/bors)
will run *all* the tests on *every* platform we support.

Depending on the scale of the change, you may see a slightly different form of `r+`:

```
@bors r+ rollup
```

The additional `rollup` tells [@bors](https://github.com/rust-lang/bors) that this change should always be "rolled up".
Changes that are rolled up are tested and merged alongside other PRs, to speed the process up.
Typically, only small changes that are expected not to conflict
with one another are marked as "always roll up".

Be patient;
this can take a while and the queue can sometimes be long.
Also, note that PRs are never merged by hand.

If it all works out, [@bors](https://github.com/rust-lang/bors) will merge your code into `main` and close the pull request.
Your code will be in the next nightly compiler :)

Source: [`pr-lifecycle`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/pr-lifecycle.md#r).
