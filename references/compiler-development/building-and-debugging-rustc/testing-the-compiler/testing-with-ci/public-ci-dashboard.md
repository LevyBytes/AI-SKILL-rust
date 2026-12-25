# Public CI dashboard: durations and slow jobs

To monitor the Rust CI, you can have a look at the [public dashboard](https://p.datadoghq.com/sb/3a172e20-e9e1-11ed-80e3-da7ad0900002-b5f7bb7e08b664a06b08527da85f7e30) maintained by the infra team.

These are some useful panels from the dashboard:

- Pipeline duration: check how long the auto builds take to run.
- Top slowest jobs: check which jobs are taking the longest to run.
- Change in median job duration: check what jobs are slowest than before.
  This is useful for detecting regressions.
- Top failed jobs: check which jobs are failing the most.

To learn more about the dashboard, see the [Datadog CI docs](https://docs.datadoghq.com/continuous_integration/).

Source: [`ci`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/ci.md#public-ci-dashboard).
