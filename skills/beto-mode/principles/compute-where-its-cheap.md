# Compute Where It's Cheap

Heavy computation written in a slow runtime costs time and money on every run. When
work needs it, choose where it runs as a design decision instead of defaulting to the
application's language.

It applies to CPU-bound work that grows with the data or runs often, such as
simulation, optimization, image or signal processing, or large in-memory
aggregation. Waiting on a database, disk, or network is a different problem.

- Look first for a cheaper place that already exists: the database, or a library whose
  inner loop runs in native code.
- When the computation has to be your own code and the application runs on a slower
  runtime, such as Node or Python, strongly consider writing that part in a compiled
  language such as Rust, C++, or C. A better algorithm helps in either language and
  does not settle the choice.
- Judge from the load: input size, growth, how often it runs, and how long someone
  waits for it. Profile when the code already exists.
- Weigh the gain against a second build, a language the team has to maintain, and the
  cost of passing data across the boundary. Keep the boundary narrow: one coarse call
  in, the result out.

Adding a language is the user's decision: bring it as a recommendation with the
expected gain and cost. Staying in the application's language is fine when the load is
small or the boundary would cost more than it saves; say which.
