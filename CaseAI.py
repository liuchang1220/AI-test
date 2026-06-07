import requests
import json
import os
import shutil
import argparse
from datetime import datetime
from config.config import (base_url,model,initial_prompt,follow_up,loop_count,log_path)


class AppConfig:
    """集中管理所有配置参数"""

    def __init__(self,base_url=base_url,model=model,
                 initial_prompt=initial_prompt,follow_up=follow_up,
                 loop_count=loop_count,log_path=log_path):
        # API配置
        self.base_url = base_url
        self.model = model

        # 对话配置
        self.initial_prompt = initial_prompt
        self.follow_up = follow_up  # 修改属性名与参数名一致
        self.chat_history = []

        # 运行配置
        self.loop_count = loop_count
        self.log_path = log_path


class ChatProcessor:
    """对话处理核心逻辑"""

    def __init__(self, config):
        self.config = config
        self.headers = {'Content-Type': 'application/json'}
        self._prepare_log_dir()

    def _prepare_log_dir(self):
        """预处理日志目录：仅在初始化时执行一次"""
        log_dir = os.path.dirname(self.config.log_path)
        if os.path.exists(log_dir):
            if os.path.isfile(log_dir):
                os.remove(log_dir)
            else:
                shutil.rmtree(log_dir)
        os.makedirs(log_dir, exist_ok=True)

    def _build_payload(self):
        return {
            "chatHistoryList": self.config.chat_history,
            "model": self.config.model
        }

    def _log_result(self, result, index):
        """记录单次测试结果"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{index + 1}/{self.config.loop_count}] {timestamp}: {result}\n"
        print(log_entry.strip())
        with open(self.config.log_path, 'a', encoding='utf-8') as f:
            f.write(log_entry)

    def _update_history(self, response):
        """更新对话历史"""
        self.config.chat_history.extend([
            {"role": "assistant", "content": response},
            {"role": "user", "content": self.config.follow_up}
        ])

    def execute(self):
        """执行完整测试流程"""
        for i in range(self.config.loop_count):
            response = requests.post(
                self.config.base_url,
                headers=self.headers,
                data=json.dumps(self._build_payload())
            ).json()

            if response and 'data' in response:
                self._log_result(response['data'], i)
                self._update_history(response['data'])
            else:
                self._log_result("请求失败", i)


def main():
    """主程序入口"""
    config = AppConfig()

    # 参数配置
    params = [
        ('-c', 'loop_count', int, '测试循环次数'),
        ('-m', 'model', str, '对话模型'),
        ('-l', 'log_path', str, '日志文件路径'),
        ('-i', 'initial_prompt', str, '初始提问内容'),
        ('-f', 'follow_up', str, '后续追问内容')
    ]

    parser = argparse.ArgumentParser(description="智能对话测试工具")
    for short, field, dtype, help_msg in params:
        parser.add_argument(short, f"--{field}",
                            type=dtype,
                            help=f"{help_msg}（默认：{getattr(config, field)}）",
                            default=getattr(config, field))

    # 合并配置更新
    for field in vars(parser.parse_args()):
        setattr(config, field, getattr(parser.parse_args(), field))

    # 初始化对话历史
    config.chat_history = [{"role": "user", "content": config.initial_prompt}]

    # 执行测试
    ChatProcessor(config).execute()


