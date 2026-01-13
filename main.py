"""
实况图片制作工具 - 主程序
支持手动添加视频和图片，调整分辨率和时长
"""
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
from pathlib import Path
from video_processor import LivePhotoProcessor


class LivePhotoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("实况图片制作工具")
        self.root.geometry("800x600")
        
        self.processor = LivePhotoProcessor()
        
        # 文件路径
        self.image_path = tk.StringVar()
        self.video_path = tk.StringVar()
        self.output_dir = tk.StringVar(value=str(Path.home() / "Desktop"))
        
        # 参数设置
        self.resolution_var = tk.StringVar(value="1080x1920")
        self.duration_var = tk.StringVar(value="3")
        
        self.setup_ui()
    
    def setup_ui(self):
        """设置用户界面"""
        # 主框架
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 配置网格权重
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        row = 0
        
        # 标题
        title_label = ttk.Label(main_frame, text="实况图片制作工具", 
                               font=("Microsoft YaHei", 16, "bold"))
        title_label.grid(row=row, column=0, columnspan=3, pady=(0, 20))
        row += 1
        
        # 图片选择
        ttk.Label(main_frame, text="封面图片:").grid(row=row, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.image_path, width=50).grid(
            row=row, column=1, sticky=(tk.W, tk.E), padx=5, pady=5)
        ttk.Button(main_frame, text="选择图片", command=self.select_image).grid(
            row=row, column=2, pady=5)
        row += 1
        
        # 视频选择
        ttk.Label(main_frame, text="视频文件:").grid(row=row, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.video_path, width=50).grid(
            row=row, column=1, sticky=(tk.W, tk.E), padx=5, pady=5)
        ttk.Button(main_frame, text="选择视频", command=self.select_video).grid(
            row=row, column=2, pady=5)
        row += 1
        
        # 分隔线
        ttk.Separator(main_frame, orient='horizontal').grid(
            row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=15)
        row += 1
        
        # 参数设置标题
        ttk.Label(main_frame, text="参数设置", 
                 font=("Microsoft YaHei", 12, "bold")).grid(
            row=row, column=0, columnspan=3, sticky=tk.W, pady=(0, 10))
        row += 1
        
        # 分辨率设置
        ttk.Label(main_frame, text="输出分辨率:").grid(row=row, column=0, sticky=tk.W, pady=5)
        resolution_frame = ttk.Frame(main_frame)
        resolution_frame.grid(row=row, column=1, sticky=tk.W, padx=5, pady=5)
        
        resolutions = ["1080x1920", "720x1280", "1080x1080", "720x720", "自定义"]
        resolution_combo = ttk.Combobox(resolution_frame, textvariable=self.resolution_var,
                                       values=resolutions, width=20)
        resolution_combo.pack(side=tk.LEFT)
        ttk.Label(resolution_frame, text=" (宽x高)").pack(side=tk.LEFT)
        row += 1
        
        # 时长设置
        ttk.Label(main_frame, text="视频时长:").grid(row=row, column=0, sticky=tk.W, pady=5)
        duration_frame = ttk.Frame(main_frame)
        duration_frame.grid(row=row, column=1, sticky=tk.W, padx=5, pady=5)
        
        ttk.Entry(duration_frame, textvariable=self.duration_var, width=10).pack(side=tk.LEFT)
        ttk.Label(duration_frame, text=" 秒 (实况图片建议 3-5 秒)").pack(side=tk.LEFT)
        row += 1
        
        # 输出目录
        ttk.Label(main_frame, text="输出目录:").grid(row=row, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.output_dir, width=50).grid(
            row=row, column=1, sticky=(tk.W, tk.E), padx=5, pady=5)
        ttk.Button(main_frame, text="选择目录", command=self.select_output_dir).grid(
            row=row, column=2, pady=5)
        row += 1
        
        # 分隔线
        ttk.Separator(main_frame, orient='horizontal').grid(
            row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=15)
        row += 1
        
        # 进度显示
        self.progress_label = ttk.Label(main_frame, text="就绪", foreground="green")
        self.progress_label.grid(row=row, column=0, columnspan=3, pady=10)
        row += 1
        
        # 生成按钮
        generate_btn = ttk.Button(main_frame, text="生成实况图片", 
                                  command=self.generate_live_photo,
                                  style="Accent.TButton")
        generate_btn.grid(row=row, column=0, columnspan=3, pady=20)
        row += 1
        
        # 说明文本
        info_text = """
说明:
1. 选择一张图片作为封面（支持 JPG, PNG 等格式）
2. 选择一个视频文件（支持 MP4, MOV, AVI 等格式）
3. 设置输出分辨率和视频时长
4. 点击生成按钮，将自动处理并输出实况图片文件
        """
        info_label = ttk.Label(main_frame, text=info_text, 
                              foreground="gray", justify=tk.LEFT)
        info_label.grid(row=row, column=0, columnspan=3, sticky=tk.W, pady=10)
    
    def select_image(self):
        """选择图片文件"""
        filename = filedialog.askopenfilename(
            title="选择封面图片",
            filetypes=[
                ("图片文件", "*.jpg *.jpeg *.png *.bmp"),
                ("所有文件", "*.*")
            ]
        )
        if filename:
            self.image_path.set(filename)
    
    def select_video(self):
        """选择视频文件"""
        filename = filedialog.askopenfilename(
            title="选择视频文件",
            filetypes=[
                ("视频文件", "*.mp4 *.mov *.avi *.mkv *.wmv"),
                ("所有文件", "*.*")
            ]
        )
        if filename:
            self.video_path.set(filename)
    
    def select_output_dir(self):
        """选择输出目录"""
        directory = filedialog.askdirectory(title="选择输出目录")
        if directory:
            self.output_dir.set(directory)
    
    def generate_live_photo(self):
        """生成实况图片"""
        # 验证输入
        if not self.image_path.get():
            messagebox.showerror("错误", "请选择封面图片")
            return
        
        if not self.video_path.get():
            messagebox.showerror("错误", "请选择视频文件")
            return
        
        if not os.path.exists(self.image_path.get()):
            messagebox.showerror("错误", "图片文件不存在")
            return
        
        if not os.path.exists(self.video_path.get()):
            messagebox.showerror("错误", "视频文件不存在")
            return
        
        # 解析分辨率
        try:
            resolution = self.resolution_var.get()
            if 'x' in resolution:
                width, height = map(int, resolution.split('x'))
            else:
                raise ValueError("分辨率格式错误")
        except:
            messagebox.showerror("错误", "分辨率格式错误，应为 宽x高，如 1080x1920")
            return
        
        # 解析时长
        try:
            duration = float(self.duration_var.get())
            if duration <= 0:
                raise ValueError("时长必须大于0")
        except:
            messagebox.showerror("错误", "时长必须是正数")
            return
        
        # 开始处理
        self.progress_label.config(text="正在处理...", foreground="blue")
        self.root.update()
        
        try:
            output_path = self.processor.create_live_photo(
                image_path=self.image_path.get(),
                video_path=self.video_path.get(),
                output_dir=self.output_dir.get(),
                resolution=(width, height),
                duration=duration
            )
            
            self.progress_label.config(text="生成成功！", foreground="green")
            messagebox.showinfo("成功", f"实况图片已生成：\n{output_path}")
            
        except Exception as e:
            self.progress_label.config(text="生成失败", foreground="red")
            messagebox.showerror("错误", f"处理失败：\n{str(e)}")


def main():
    root = tk.Tk()
    app = LivePhotoApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
