# 实况图片制作工具

一个跨平台的实况图片（Live Photo）制作工具，支持手动添加视频和图片，自定义分辨率和时长。

## 功能特性

- ✨ 简单易用的 GUI 界面
- 🎨 自定义输出分辨率（支持常用尺寸和自定义）
- ⏱️ 灵活的视频时长控制
- 🖼️ 自动处理图片和视频缩放裁剪
- 🔧 基于 ffmpeg 的高质量视频处理
- 💻 跨平台支持（Windows / Linux / macOS）

## 系统要求

- Python 3.7+
- ffmpeg（必须安装并在系统 PATH 中）

## 安装

### 1. 克隆或下载项目

```bash
git clone <repository-url>
cd live-photo
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

> 注意：tkinter 通常随 Python 一起安装，无需额外安装

### 3. 安装 ffmpeg

#### Windows
1. 从 [ffmpeg 官网](https://ffmpeg.org/download.html) 下载 Windows 版本
2. 解压到任意目录（如 `C:\ffmpeg`）
3. 将 `bin` 目录添加到系统 PATH（如 `C:\ffmpeg\bin`）
4. 打开新的命令行窗口，运行 `ffmpeg -version` 验证安装

#### Linux (Ubuntu/Debian)
```bash
sudo apt-get update
sudo apt-get install ffmpeg
```

#### macOS
```bash
brew install ffmpeg
```

## 使用方法

### 启动程序

```bash
python main.py
```

### 操作步骤

1. **选择封面图片**：点击"选择图片"按钮，选择一张图片作为封面
2. **选择视频文件**：点击"选择视频"按钮，选择要处理的视频
3. **设置参数**：
   - 分辨率：选择预设分辨率或输入自定义格式（如 1080x1920）
   - 时长：设置输出视频的长度（秒），建议 3-5 秒
4. **选择输出目录**：设置生成文件的保存位置（默认为桌面）
5. **生成**：点击"生成实况图片"按钮开始处理

## 文件结构

```
live-photo/
├── main.py              # 主程序（GUI界面）
├── video_processor.py   # 视频处理模块
├── requirements.txt     # Python依赖
└── README.md           # 说明文档
```

## 输出说明

生成的文件将包含：
- `live_photo_YYYYMMDD_HHMMSS_video.mp4` - 处理后的视频文件
- `live_photo_YYYYMMDD_HHMMSS_cover.jpg` - 处理后的封面图片

## 技术细节

### 视频处理参数

- 编码器：H.264 (libx264)
- 质量：CRF 23（平衡质量和文件大小）
- 音频：AAC 128kbps
- 缩放策略：保持宽高比缩放后居中裁剪

### 图片处理参数

- 格式：JPEG
- 质量：高（q:v 2）
- 缩放策略：与视频相同

## 常见问题

### 1. 提示"无法找到 ffmpeg"

确保 ffmpeg 已安装并添加到系统 PATH。可以在命令行运行 `ffmpeg -version` 检查。

### 2. 视频处理失败

- 检查视频文件是否损坏
- 确认视频格式被 ffmpeg 支持
- 查看错误信息获取详细原因

### 3. 输出视频画面被裁剪

这是正常的。为了适应目标分辨率，程序会先缩放再居中裁剪。如果不希望裁剪，请选择与原视频相近的宽高比。

## 扩展开发

### 添加新功能建议

- [ ] 视频预览功能
- [ ] 批量处理多个文件
- [ ] 更多视频滤镜效果
- [ ] 导出为 iOS Live Photo 格式
- [ ] 添加水印功能
- [ ] 视频片段选择（起止时间）

### 自定义修改

修改 `video_processor.py` 中的 ffmpeg 参数可以调整输出质量和效果。

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！
