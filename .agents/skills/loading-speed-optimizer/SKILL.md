# Loading Speed Optimizer

- Measure startup and route-level latency before optimizing.
- Render useful cached data immediately; refresh live data in the background.
- Parallelize independent startup requests and isolate optional failures with `Promise.allSettled`.
- Lazy-load heavy profiles, 3D scenes, and secondary tabs; preserve already-correct lazy boundaries.
- Set request timeouts, bounded cache TTL/size, and request deduplication.
- Prevent overlapping intervals and abort obsolete requests; do not reduce the underlying dataset to make the UI appear faster.
