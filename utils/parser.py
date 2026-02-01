# utils/parser.py

import re

def extract_rating(analysis_text):
    """
    从 GPT 返回的分析文本中提取 Tracking Value 星级评分。
    如："Tracking Value: ★★★★☆" -> 返回 "★★★★☆"
    """
    match = re.search(r"Tracking Value:\s*([★☆]{3,5})", analysis_text)
    return match.group(1) if match else "N/A"
