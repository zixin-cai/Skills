# Check timing and framing in the export

## Set the time base

Start constant-rate video at frame 0. Multiply each **cumulative boundary** in seconds by the frame rate and round to the nearest integer, rounding half frames up in this example. Subtract adjacent boundaries for shot lengths. At 25 fps, three 0.7-second shots have boundaries 0, 18, 35, 53 and lengths 18, 17, 18. Rounding each to 18 adds a frame. Count a six-frame dissolve overlap once. Keep fractional rates such as 30000/1001 exact. Use presentation timestamps for variable-rate footage.

Follow speech across cuts within a sentence. In the 30 fps talking-head version, “But there are steps” starts on frame 60 and ends before 105, spanning the cut at 72.

```srt
1
00:00:02,000 --> 00:00:03,500
But there are steps
```

Break by meaning, keeping “Avoid steps” and “11 minutes” intact. Compare numbers, negations and UI text with the recording. If a caption competes with map tracking, establish the map earlier or highlight the route after speech. Tighten editable narration and preserve all required wording in verbatim captions. Check sync at the start, middle and end. For increasing drift, inspect speed changes, time base and removed sections.

## Reframe before adding text

Filling a 9∶16 portrait frame with 1920×1080 footage at original height leaves about 608 pixels of width. A centered crop covers roughly x = 656–1264. A control at 280 and a destination at 1570 cannot both survive a single full-bleed crop.

- With layers, simplify the map above a control detail, preserving road orientation. Update the map in place after the action. Remove unrelated sidebars to keep labels readable.
- With a recording alone, establish the full view, cut to the control, then show the full result. If simultaneous visibility is evidence, retain the wide view and put a synchronized enlargement in the margin with its source region marked.
- Check the target player's right buttons, bottom title and subtitle overlays. Place text where the entire shot stays clear. Test the brightest, darkest and busiest frames. If the player is unavailable, report that only in-frame overlaps were checked. Enable external captions to detect collisions with burned-in text.

## Inspect the export

If FFmpeg is installed, run these checks in a separate inspection directory. This example assumes the product demo shot list and an export named cut.mp4. Existing image names stop the extraction.

```sh
ffprobe -v error -select_streams v:0 -count_frames -show_entries stream=width,height,avg_frame_rate,nb_read_frames,duration -of default=nw=1 cut.mp4
ffmpeg -n -v error -i cut.mp4 -map 0:v:0 -vf "select='eq(n,0)+eq(n,59)+eq(n,60)+eq(n,78)+eq(n,85)+eq(n,86)+eq(n,94)+eq(n,149)+eq(n,150)+eq(n,197)+eq(n,198)+eq(n,299)'" -fps_mode passthrough check-%02d.png
```

Expect 300 frames, 10 seconds and 12 images numbered from 01 in selection order. Check 02/03 for pointer reversal, 05/06 for the press, 07 for feedback, 08/09 for eye continuity, 10/11 for a settled image and 12 for the last frame. For missing images, check export range and rate. For another edit, sample both sides of its cuts, action peaks, first readable frames and final frame.

Watch continuously at normal speed and target size. Check whether the action and outcome read on mute and whether speech aligns with feedback when audible. Watch two loop cycles for flashes or an extra hold. Still frames cannot establish smooth playback. Check external captions and each audio track separately.
