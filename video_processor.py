"""
视频处理模块
使用 ffmpeg 处理视频和图片
"""
import subprocess
import os
import shutil
from pathlib import Path
from datetime import datetime


class LivePhotoProcessor:
    """实况图片处理器"""
    
    def __init__(self):
        self.ffmpeg_path = self.find_ffmpeg()
        
    def find_ffmpeg(self):
        """查找 ffmpeg 可执行文件"""
        # 首先检查是否在系统路径中
        ffmpeg_cmd = "ffmpeg.exe" if os.name == 'nt' else "ffmpeg"
        
        if shutil.which(ffmpeg_cmd):
            return ffmpeg_cmd
        
        # 检查常见安装位置（Windows）
        if os.name == 'nt':
            common_paths = [
                r"C:\ffmpeg\bin\ffmpeg.exe",
                r"C:\Program Files\ffmpeg\bin\ffmpeg.exe",
                r"C:\Program Files (x86)\ffmpeg\bin\ffmpeg.exe",
            ]
            for path in common_paths:
                if os.path.exists(path):
                    return path
        
        return ffmpeg_cmd  # 返回默认值，稍后会检查
    
    def check_ffmpeg(self):
        """检查 ffmpeg 是否可用"""
        try:
            result = subprocess.run(
                [self.ffmpeg_path, "-version"],
                capture_output=True,
                text=True,
                timeout=5
            )
            return result.returncode == 0
        except Exception as e:
            raise RuntimeError(
                f"无法找到 ffmpeg。请确保 ffmpeg 已安装并在系统 PATH 中。\n"
                f"错误信息: {str(e)}"
            )
    
    def create_live_photo(self, image_path, video_path, output_dir, 
                         resolution=(1080, 1920), duration=3.0):
        """
        创建实况图片
        
        Args:
            image_path: 封面图片路径
            video_path: 视频文件路径
            output_dir: 输出目录
            resolution: 输出分辨率 (width, height)
            duration: 视频时长（秒）
        
        Returns:
            输出文件路径
        """
        # 检查 ffmpeg
        if not self.check_ffmpeg():
            raise RuntimeError("ffmpeg 不可用")
        
        # 创建输出目录
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # 生成输出文件名
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_name = f"live_photo_{timestamp}"
        
        # 处理视频
        video_output = output_dir / f"{output_name}_video.mp4"
        self.process_video(video_path, str(video_output), resolution, duration)
        
        # 处理图片
        image_output = output_dir / f"{output_name}_cover.jpg"
        self.process_image(image_path, str(image_output), resolution)
        
        return str(output_dir / output_name)
    
    def process_video(self, input_path, output_path, resolution, duration):
        """
        处理视频：调整分辨率、时长、编码
        
        Args:
            input_path: 输入视频路径
            output_path: 输出视频路径
            resolution: 目标分辨率 (width, height)
            duration: 目标时长（秒）
        """
        width, height = resolution
        
        # ffmpeg 命令
        # -i: 输入文件
        # -t: 持续时间
        # -vf: 视频滤镜（缩放和裁剪）
        # -c:v: 视频编码器
        # -crf: 质量控制（18-28，越小质量越好）
        # -preset: 编码速度预设
        # -c:a: 音频编码器
        # -y: 覆盖输出文件
        
        cmd = [
            self.ffmpeg_path,
            "-i", input_path,
            "-t", str(duration),
            "-vf", f"scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height}",
            "-c:v", "libx264",
            "-crf", "23",
            "-preset", "medium",
            "-c:a", "aac",
            "-b:a", "128k",
            "-movflags", "+faststart",
            "-y",
            output_path
        ]
        
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=300  # 5分钟超时
            )
            
            if result.returncode != 0:
                raise RuntimeError(f"视频处理失败:\n{result.stderr}")
                
        except subprocess.TimeoutExpired:
            raise RuntimeError("视频处理超时")
        except Exception as e:
            raise RuntimeError(f"视频处理出错: {str(e)}")
    
    def process_image(self, input_path, output_path, resolution):
        """
        处理图片：调整分辨率
        
        Args:
            input_path: 输入图片路径
            output_path: 输出图片路径
            resolution: 目标分辨率 (width, height)
        """
        width, height = resolution
        
        # ffmpeg 命令处理图片
        cmd = [
            self.ffmpeg_path,
            "-i", input_path,
            "-vf", f"scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height}",
            "-q:v", "2",  # 高质量
            "-y",
            output_path
        ]
        
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=60
            )
            
            if result.returncode != 0:
                raise RuntimeError(f"图片处理失败:\n{result.stderr}")
                
        except subprocess.TimeoutExpired:
            raise RuntimeError("图片处理超时")
        except Exception as e:
            raise RuntimeError(f"图片处理出错: {str(e)}")
    
    def get_video_info(self, video_path):
        """
        获取视频信息
        
        Args:
            video_path: 视频文件路径
            
        Returns:
            包含视频信息的字典
        """
        cmd = [
            self.ffmpeg_path,
            "-i", video_path,
            "-hide_banner"
        ]
        
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True
            )
            # ffmpeg 将信息输出到 stderr
            return result.stderr
            
        except Exception as e:
            raise RuntimeError(f"无法获取视频信息: {str(e)}")
