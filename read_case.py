import json
import re
from openpyxl import Workbook
from openpyxl.styles import Alignment


def parse_test_cases_to_excel():
    # 读取文件内容
    with open('case/test_case.txt', 'r', encoding='utf-8') as f:
        content = f.read()

    # 使用正则匹配所有JSON块
    json_blocks = re.findall(r'```json\n([\s\S]*?)\n```', content)
    if not json_blocks:
        raise ValueError("未找到有效的JSON数据")

    # 解析所有JSON数据
    all_test_cases = []
    for block in json_blocks:
        try:
            test_cases = json.loads(block)
            all_test_cases.extend(test_cases)
        except json.JSONDecodeError as e:
            print(f"JSON解析错误：{e}")
            continue

    # 创建Excel工作簿
    wb = Workbook()
    ws = wb.active
    ws.title = "测试用例"

    # 写入表头
    headers = ["用例编号", "用例标题", "前置条件", "操作步骤", "预期结果", "优先级"]
    ws.append(headers)

    # 设置列宽
    column_widths = {
        'A': 15, 'B': 45, 'C': 35,
        'D': 65, 'E': 65, 'F': 10
    }
    for col, width in column_widths.items():
        ws.column_dimensions[col].width = width

    # 写入测试用例数据
    for case in all_test_cases:
        # 处理列表类型的字段
        steps = '\n'.join(case.get("操作步骤", []))
        expected = '\n'.join(case.get("预期结果", []))

        row = [
            case.get("用例编号", ""),
            case.get("用例标题", ""),
            case.get("前置条件", ""),
            steps,
            expected,
            case.get("优先级", "")
        ]
        ws.append(row)

    # 设置自动换行格式
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, max_col=6):
        for cell in row:
            cell.alignment = Alignment(wrap_text=True, vertical='top')

    # 保存文件
    wb.save("测试用例.xlsx")
    print(f"成功生成Excel文件，共写入{len(all_test_cases)}条测试用例。路径：测试用例.xlsx")


if __name__ == "__main__":
    parse_test_cases_to_excel()