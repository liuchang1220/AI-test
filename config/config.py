from read_file import read_file
import os

# 读取文档内容
_doc = read_file("config/doc.txt")
_prompt = read_file("config/prompt.txt")
_follow_prompt = read_file("config/prompt_add.txt")

# 组合提示词
user_content = f"[需求文档开始]\n{_doc}\n[需求文档结束]\n\n[任务要求]\n{_prompt}"

#多轮对话提示词
follow_user_content = _follow_prompt

# API配置
base_url = "API地址"

#配置使用模型r1或v3
model = "r1"

# 对话配置
initial_prompt = user_content  # 修正了多余的逗号
follow_up = follow_user_content

# 配置运行次数
loop_count = 3

# 获取当前配置文件绝对路径
_current_file = os.path.abspath(__file__)
#项目根目录
root_path = os.path.dirname(os.path.dirname(_current_file))
#json用例写入日志
log_path = os.path.join(root_path, "case", "test_case.txt")

