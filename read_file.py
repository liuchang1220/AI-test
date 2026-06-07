def read_file(file_path, encoding='utf-8', errors=None):
    """
    读取文件并过滤空行，返回合并后的字符串

    :param file_path: 文件路径（必填）
    :param encoding: 文件编码，默认utf-8
    :param errors: 解码错误处理策略（如'ignore'、'replace'），默认严格模式
    :return: 处理后的字符串（每行末尾带换行符）
    """
    with open(file_path, 'r', encoding=encoding, errors=errors) as file:
        return ''.join(
            line.rstrip('\n') + '\n'
            for line in file
            if line.strip()
        )



