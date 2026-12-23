# Shape Before Size

Before tuning a value, ask whether the design should depend on it. A value found by
trial passes the runs you tried; its range shows whether it holds in the rest.

- Name what the value compensates for. Prefer a design that removes that need: wait
  for the event instead of choosing a longer timeout.
- Write the range that works beside the value: what fails below it, what fails above
  it. Derive each limit by calculation or from documentation. When neither settles it,
  finding that limit is the first test.
- Compare the range with the variation you do not control, such as load, latency, or
  input size. When the range is narrower, change the design.
- Test the worst cases first, and compare options by their distance to the limit, not
  by how many runs passed.
- Report a chosen value together with its range.

**Stop:** do not test a value until its range is written down, with "limit unknown"
for each limit that calculation and documentation left open.
