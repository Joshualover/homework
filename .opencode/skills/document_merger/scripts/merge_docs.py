#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
import os

# 设置UTF-8编码
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# 导入主脚本
from merge_documents import main

if __name__ == '__main__':
    sys.argv = [
        'merge_documents.py',
        '--files',
        '../../../../doc/9.100t MTS疲劳试验机.docx',
        '../../../../doc/10. 25t疲劳试验机.docx',
        '../../../../doc/11.序列动态图像采集系统.docx',
        '../../../../doc/12.多功能海洋环境模拟实验室.docx',
        '../../../../doc/13.300kN试验机.docx',
        '--output',
        '../../../../merged_lab_equipment.docx'
    ]
    main()
