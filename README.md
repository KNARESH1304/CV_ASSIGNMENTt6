Procedure Outline

Two videos containing motion were captured and used as input.

Each video was processed using Python and OpenCV to compute optical flow between consecutive frames.

The Farneback dense optical flow algorithm was applied to estimate pixel motion across frames.

Two consecutive frames were extracted from each video to analyze motion vectors.

Sample pixel locations were tracked to observe their displacement between frames.

The optical flow visualization was saved as a video output showing motion direction and magnitude.

Results
Video 1

The first video shows human motion in the scene. Optical flow analysis produced small displacement vectors, indicating slight movement between consecutive frames.

Sample motion vectors:

Pixel (648,1152) → (647.74,1149.98)

Pixel (1080,1920) → (1080.31,1918.05)

Pixel (1512,2688) → (1511.22,2686.21)

These results indicate small vertical and horizontal movements corresponding to natural body motion.

Video 2

The second video shows a road scene captured while the camera was moving. Optical flow results show larger motion vectors due to camera movement.

Sample motion vectors:

Pixel (576,324) → (553.81,318.73)

Pixel (960,540) → (952.66,543.46)

Pixel (1344,756) → (1344.00,756.00)

The larger displacement confirms motion caused by camera movement and scene depth.

Video Output

The output videos visualize optical flow using color-coded motion fields.
Moving regions show stronger motion patterns, while static areas have minimal motion. The visualization clearly highlights the direction and magnitude of motion in both videos.

Key Observations

Optical flow successfully detects pixel displacement between frames.

Small motion vectors correspond to subtle object movement.

Larger motion vectors occur when the camera or objects move significantly.

Static regions in the frames produce near-zero motion vectors.

Conclusion

The experiment demonstrates that optical flow effectively estimates motion between consecutive video frames. The generated motion vectors and visualization provide clear information about object movement and scene dynamics.