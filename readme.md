# Slide & Audio Extractor (AI-Generated Tool) 
视频转音频+关键图片（不再截图！）
Tired of manual screenshots during online lectures? Use this slide extractor to automatically capture every presentation frame and extract audio for transcription.
Turn lengthy meeting recordings into concise image folders. This tool automatically detects scene changes to save only the unique slides you need.
The ultimate utility for creators. Extract high-quality PNG frames and MP3 audio from any video with customizable sensitivity settings.

## Inspiration & AI Collaboration | 灵感来源与 AI 协作
EN: This project was inspired by the pain points of watching educational videos and webinars. While many excellent tools already exist, I collaborated with AI to build this lightweight, tailored and locally running solution. It perfectly fits my workflow, and I’m archiving it here as a successful example of human-AI co-creation.

ZH: 本项目的灵感来自看某些教学视频或在线讲座时的痛点（如手动截图太累）。虽然网上已经有许多类似的优秀项目，但这是我通过与 AI 协作、根据个人需求量身定制的轻量化，本地化方案。实测非常好用，特此存档，记录这次高效的人机合作。

## Use Case
1. Extract slides from video, automatic lecture screenshot, convert MP4 to PDF slides and audio, save presentation frames.
2. Meeting video to slides, zoom meeting frame grabber, extract keyframes from webinar, video content archiving.
3. Video frame extractor for editors, split audio from MP4, high-quality video snapshots, video-to-audio converter.

ONE more reason:
Saving enormous amount of storing space and time: Eg. Video mp4 3.5GB -> Audio + slides 148MB
---
(CHI中文)使用场景
视频自动转PPT截图、网课笔记提取工具、录播课幻灯片抓取、视频音频分离;
会议视频转幻灯片、Webinar 关键帧提取、视频内容存档工具、自动生成会议简报;
视频关键帧提取、视频素材自动截取、MP4转MP3工具、视频转长图素材
省时省空间，3.5GB视频变为148MB音频+截图（1/10容量占用）


## How it Works
This application automates the process of extracting static slides from a video file and saving the audio track separately. It uses frame-by-frame delta analysis to identify when a slide has changed. 
Ideally, run the script locally, and use the GUI to select the video, as well as the output path. Wait for a while and you will get mp3 and slides:)
---
长时间的录播课（如 Zoom 录像、网课）时，手动截图非常耗时。该工具可以自动抓取每一张 PPT 幻灯片并提取音频（用于转写文字）
整理公司内部会议或技术分享的回放。通过此工具，可以快速得到一份只有“干货”（幻灯片）的文件夹，避免反复拖动进度条；同时，完全本地运行可以避免隐私泄露
视频剪辑师或自媒体博主：从长视频中提取特定静止画面作为封面或插图，同时提取音频进行后期配音或播客制作

## Customizable Parameters
You can modify the sensitivity of the extraction by changing these variables within the `extract_slides` method:

1.  **`frame_skip`**: Current: `int(fps)`. 
    * *Effect:* Analyzes 1 frame per second. Decrease this (e.g., `int(fps/2)`) for higher accuracy, or increase it to speed up processing.
2.  **`DIFF_THRESHOLD`**: Current: `30`.
    * *Effect:* The sensitivity to color/brightness changes in pixels. Lower = more sensitive.
3.  **`PERCENTAGE_CHANGE_THRESHOLD`**: Current: `10.0`.
    * *Effect:* What % of the screen must change to trigger a "new slide." If your videos have small animations (like a talking head in the corner), increase this to `20.0` or `30.0` to avoid duplicate slides.
4.  **`GaussianBlur`**: Current: `(5, 5)`.
    * *Effect:* Smooths out video "noise." Larger numbers (must be odd, like `9, 9`) help ignore grainy video quality.

---
1. frame_skip（帧跳跃步长）
当前值： int(fps)
作用： 决定分析视频的频率。默认设置为每秒分析 1 帧。
调整建议： 减小此值（例如 int(fps/2)）可以提高检测精度，防止错过切换极快的幻灯片；增大此值则能显著加快处理速度。

2. DIFF_THRESHOLD（像素差异阈值）
当前值： 30
作用： 判断单个像素点是否发生变化的灵敏度（取值范围 0-255）。
调整建议： 调低该值会使程序对颜色/亮度的微小变化更敏感。如果视频画质很清晰，可以保持现状；如果视频压缩严重，可能需要稍微调高。

3. PERCENTAGE_CHANGE_THRESHOLD（画面变化百分比阈值）
当前值： 10.0
作用： 触发“保存新幻灯片”所需的画面变化比例。即：屏幕上百分之多少的像素发生了改变，才判定为切换了下一页。
调整建议： 如果视频画面角落有**讲师头像（Talking Head）**或循环小动画，请将此值提高到 20.0 或 30.0，以避免因为讲师动作生成大量重复的幻灯片。

4. GaussianBlur（高斯模糊核）
当前值： (5, 5)
作用： 用于平滑视频中的“噪点”或压缩残留带来的视觉杂质。
调整建议： 数字越大，模糊效果越强，能更好地忽略画质较差（有雪花感）的视频干扰。注意：数值必须是奇数（如 (9, 9)）。
---

## License & Usage
- **Nature:** This tool was generated with the assistance of AI.
- **Usage:** Strictly for **Personal Use Only**. 
- **Commercial Use:** Not permitted without further review and manual refactoring.
- **Disclaimer:** Provided "as-is" for convenience. Use at your own risk.

## Note on Branding
This script uses standard CustomTkinter UI components. To add your own logo, use the `CTkImage` component in the header section.
