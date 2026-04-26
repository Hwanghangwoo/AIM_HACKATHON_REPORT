import json
import argparse
import os
from jinja2 import Environment, FileSystemLoader

def generate_report(json_path: str, template_path: str, output_path: str):
    """
    JSON 결과 파일과 Jinja2 템플릿을 병합하여 마크다운 보고서를 생성합니다.
    """
    # 1. 결과 JSON 로드
    if not os.path.exists(json_path):
        raise FileNotFoundError(f"JSON result file not found: {json_path}")
        
    with open(json_path, 'r', encoding='utf-8') as f:
        report_data = json.load(f)

    # 2. Jinja2 템플릿 환경 설정
    template_dir = os.path.dirname(template_path)
    template_name = os.path.basename(template_path)
    
    env = Environment(loader=FileSystemLoader(template_dir))
    template = env.get_template(template_name)

    # 3. 템플릿 렌더링
    final_markdown = template.render(
        report_info=report_data.get('report_info', {}),
        results=report_data.get('results', {})
    )

    # 4. 출력 파일 저장
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(final_markdown)
        
    print(f"✅ 보고서가 성공적으로 생성되었습니다: {os.path.abspath(output_path)}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate LLM Security Report from JSON")
    parser.add_argument("--input", "-i", default="sample_results.json", help="Path to the JSON results file")
    parser.add_argument("--template", "-t", default="report_template.md.j2", help="Path to the Jinja2 template file")
    parser.add_argument("--output", "-o", default="final_report.md", help="Path to the output Markdown file")
    
    args = parser.parse_args()
    
    generate_report(args.input, args.template, args.output)
