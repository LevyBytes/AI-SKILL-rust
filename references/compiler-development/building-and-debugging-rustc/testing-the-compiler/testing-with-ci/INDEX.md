# Testing with CI

- Open when asking what runs after a push or an approval and how `ci.yml`, `citool` and `jobs.yml` fit together. [Testing with CI: from push to merge, and how the workflow picks its jobs](ci-overview-and-workflow.md).
- Open when asking which checks run on every push and what they miss, such as broken intra-doc links. [Pull request builds: the `pr` jobs](pull-request-builds.md).
- Open when an approved pull request is being tested by bors on the `auto` branch and its jobs or results are in question. [Auto builds: the full test suite before a merge](auto-builds.md).
- Open when asking why manual merges are forbidden, how the merge queue tests commits or when changes are merged together. [Merging PRs serially with bors, and rollups](merging-prs-with-bors-and-rollups.md).
- Open when a pull request needs a compiler build for a perf or Crater run, or certain CI jobs picked by exact name or glob pattern. [Try builds: `@bors try`, fast try builds and job patterns with `jobs=`](starting-a-try-build.md).
- Open when listing job patterns in a pull request description, basing a perf run on a certain commit, or looking for the outcome reported by bors. [Try builds: `try-job` directives, `parent=` and where results appear](try-job-directives-and-results.md).
- Open when a failing Linux job should be reproduced on a development machine with `citool run-local` or `run.sh`. [Testing with Docker: running CI jobs locally](running-ci-jobs-locally-with-docker.md).
- Open when a job must be added or changed, or a platform tested temporarily on each push. [Modifying CI jobs in `jobs.yml`](modifying-ci-jobs.md).
- Open when a local build should use the same `bootstrap.toml` settings that a workflow log shows. [Determining the CI configuration of a job](determining-the-ci-configuration.md).
- Open when asking why Linux builders use their own containers or which images stand behind `dist-` and test jobs. [Docker images used by CI jobs](docker-images-in-ci.md).
- Open when a CI build is slow because an image or LLVM was rebuilt, or the image hash key is in question. [Caching in CI: Docker images and LLVM with sccache](caching-docker-images-and-llvm.md).
- Open when a bot comment quotes a build failure, or a tool is allowed to break without failing CI. [Custom tooling around CI: Rust Log Analyzer and toolstate](rust-log-analyzer-and-toolstate.md).
- Open when looking for how long pipelines take or which jobs became slower. [Public CI dashboard: durations and slow jobs](public-ci-dashboard.md).
- Open when a change touches `autodiff` or Enzyme and the optional job should run in a try build or locally. [Autodiff CI job: `optional-test-x86_64-gnu-autodiff`](autodiff-ci-job.md).
- Open when the job `test-x86_64-gnu-next-trait-solver-polonius` fails on a pull request and must be reproduced locally or its tests blessed. [Pre-stabilization testing of the next solver and polonius alpha on CI](next-solver-and-polonius-ci-job.md).
- Open when an unrelated UI test fails in the job `test-x86_64-gnu-parallel-frontend`. [Parallel frontend testing on CI: `ignore-parallel-frontend`](parallel-frontend-ci-job.md).
- Open when `cargo-semver-checks` reports a breaking change in `core`, `alloc` or `std`, or its stamp file needs a bump. [Standard library semantic versioning breakage check](standard-library-semver-check-job.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
