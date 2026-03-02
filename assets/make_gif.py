import PIL.Image
# 给新版 Pillow 打个补丁，把新名字强行映射回老名字
if not hasattr(PIL.Image, 'ANTIALIAS'):
    PIL.Image.ANTIALIAS = PIL.Image.Resampling.LANCZOS

from moviepy.editor import VideoFileClip

# 1. 填入你的 mp4 视频路径 (注意前面的 r 不要漏掉)
video_path = r"E:\desktop\投递阶段\Optimized-YOLOv11-RemoteSensing\assets\camera_output.mp4"

# 2. 加载视频
clip = VideoFileClip(video_path)

# 3. 截取精华片段：比如从第 5 秒开始，到第 12 秒结束（总共 7 秒，请根据你的视频自行调整）
subclip = clip.subclip(1, 14)

# 4. 压缩与转换：将宽度调整为 800 像素，帧率设为 10
final_clip = subclip.resize(width=800).set_fps(10)

# 5. 导出为 GIF
final_clip.write_gif(r"E:\desktop\投递阶段\Optimized-YOLOv11-RemoteSensing\assets\demo.gif", program='ffmpeg')

print("GIF 转换完成！")