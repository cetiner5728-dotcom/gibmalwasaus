# Memory Leak & Performance

- Bound in-memory caches by TTL and maximum entry count; evict expired/old entries.
- Deduplicate in-flight requests and prevent overlapping polling cycles.
- Clean up timers, event listeners, subscriptions, observers, and abort controllers on teardown.
- Dispose WebGL/Three.js geometries, materials, textures, renderers, and animation loops when views unmount.
- Avoid retaining full historical datasets in UI state when paging or virtualization is appropriate; do not hide or delete data.
- Profile before and after changes; prioritize Render memory and mobile-browser memory.
