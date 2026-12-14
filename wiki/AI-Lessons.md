# AI Lessons Learned — Prime Solution

This page captures what I learned while building, modernizing, and testing **Prime-solution** with AI coding tools.

## Key Takeaways

- Iterating with AI on native extension compatibility across Python 3.11+ reinforced the value of testing both pure-Python fallbacks and native fast paths in CI.
- Pinning down strict boundary semantics (`strictly less than N`, e.g., below 5 is `[2, 3]`) prevented off-by-one regressions.
- Benchmarking algorithmic improvements alongside unit tests ensured speedups never traded away correctness.

## Workflow Notes

- I keep verification automated (unit tests, linters, or offline checks) so AI-assisted changes are validated objectively rather than by eye.
- I review security-sensitive paths—credentials, proxy headers, serialization, and file I/O—explicitly before publishing a repository.
