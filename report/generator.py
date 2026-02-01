# report/generator.py

from jinja2 import Environment, FileSystemLoader
from datetime import datetime
from pathlib import Path

def generate_report(sections, output_path="gpt_tailwind_option_report.html"):
    """
    使用栏目式模板渲染日报
    """
    # 1. 设置 Jinja2 环境，指向 emails 目录
    env = Environment(loader=FileSystemLoader("emails"))
    template = env.get_template("template.html")

    # 2. 渲染模板
    rendered = template.render(
        date=datetime.now().strftime("%Y-%m-%d"),
        sections=sections
    )

    # 3. 确保输出目录存在
    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)

    # 4. 写入渲染后的 HTML
    output_file.write_text(rendered, encoding="utf-8")
    print(f"✅ Report generated: {output_path}")
