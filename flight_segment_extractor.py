import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import tkinter.font as tkFont # 导入字体模块

def extract_segments():
    """从输入的航线中提取所有不重复的航段（包括非相邻城市间的直达航段）"""
    input_text = input_textbox.get("1.0", tk.END).strip()
    if not input_text:
        output_textbox.delete("1.0", tk.END)
        output_textbox.insert(tk.END, "请输入航线数据。")
        # 清空数量标签
        result_count_label.config(text="航段数量: 0")
        return

    lines = input_text.splitlines()
    segments_set = set()

    for line in lines:
        line = line.strip()
        if not line:
            continue
        # 按 '=' 分割航线
        cities = line.split('=')
        # 如果城市数少于2，跳过
        if len(cities) < 2:
            continue

        # 生成所有可能的航段：从第 i 个城市到第 j 个城市 (i < j)
        for i in range(len(cities)):
            for j in range(i + 1, len(cities)):
                segment = f"{cities[i]}={cities[j]}"
                segments_set.add(segment)

    # 清空输出框
    output_textbox.delete("1.0", tk.END)
    # 输出所有不重复航段（按字母顺序排序，可选）
    sorted_segments = sorted(segments_set)
    for seg in sorted_segments:
        output_textbox.insert(tk.END, seg + "\n")

    # 更新数量标签
    count = len(sorted_segments)
    result_count_label.config(text=f"航段数量: {count}")

# 创建主窗口
root = tk.Tk()
root.title("航线转航段提取器")
root.geometry("800x600")  # 设置窗口大小

# 设置样式
style = ttk.Style()
style.theme_use('default')  # 使用默认主题，确保在Windows上显示正常

# 定义标签字体
label_font = tkFont.Font(family="TkDefaultFont", size=16)

# 创建主框架
main_frame = ttk.Frame(root, padding="10")
main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

# 配置网格权重，使组件随窗口大小调整
root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)
main_frame.columnconfigure(0, weight=1)
main_frame.columnconfigure(1, weight=1)
main_frame.rowconfigure(0, weight=0)  # 标签行
main_frame.rowconfigure(1, weight=1)  # 文本框行
main_frame.rowconfigure(2, weight=0)  # 按钮行

# 左侧输入框标签
input_label = ttk.Label(main_frame, text="航线 (每行一条):", font=label_font) # 添加 font 参数
input_label.grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)

# 右侧输出框标签
output_label = ttk.Label(main_frame, text="航段 (不重复):", font=label_font) # 添加 font 参数
output_label.grid(row=0, column=1, sticky=tk.W, padx=5, pady=5)

# 右侧输出框上方，用于显示数量的标签
result_count_label = ttk.Label(main_frame, text="航段数量: 0", font=("TkDefaultFont", 16))  # 移除 bold
result_count_label.grid(row=0, column=1, sticky=tk.E, padx=5, pady=5)  # 放在右上角，与 output_label 同行

# 左侧输入框
input_textbox = scrolledtext.ScrolledText(main_frame, wrap=tk.WORD, width=40, height=20)
input_textbox.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5, pady=5)

# 右侧输出框
output_textbox = scrolledtext.ScrolledText(main_frame, wrap=tk.WORD, width=40, height=20)
output_textbox.grid(row=1, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5, pady=5)

# 提取按钮
extract_button = ttk.Button(main_frame, text="提取航段", command=extract_segments)
extract_button.grid(row=2, column=0, columnspan=2, pady=10)

# 运行主循环
root.mainloop()