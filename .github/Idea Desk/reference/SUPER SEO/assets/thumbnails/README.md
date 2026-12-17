# assets/thumbnails/<video-id>/

One folder per VOD. Suggested contents:

```text
<video-id>/
├─ brief.md            the thumbnail brief (focal, text, promise, 120 px test)
├─ live.jpg            what is currently on the video (screenshot)
├─ candidate-a.png
├─ candidate-b.png
└─ result.md           CTR before/after, floor met, verdict
```

Rules:

- Thumbnails over ~2 MB go in Git LFS, not plain git.
- Never ship a raw menu, a fake UI, red circles, or arrows at nothing.
- Text ≤ 4 words and must not repeat the title.
- The image may be louder than the video; it may never be about a different
  video.
- A/B test one variable at a time. Floor: ~1,000 impressions or 7 days,
  whichever is later. Write the stop rule before the test.
