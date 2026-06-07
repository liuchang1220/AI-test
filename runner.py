import CaseAI
from read_case import parse_test_cases_to_excel
import time

print("="*20+"DeepSeek-R1正在生成测试用例中...预计需要5分钟，请耐心等待"+"="*20)

#执行生成测试用例
CaseAI.main()

#解析报错到excel
parse_test_cases_to_excel()

print("="*30+"DeepSeek-R1测试用例生成已完成，请查看excel文件"+"="*30)
time.sleep(5)