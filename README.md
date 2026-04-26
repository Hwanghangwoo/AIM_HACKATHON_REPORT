# 📝 LLM 통합 보안 진단 보고서 생성기 (Report Generator)

이 디렉토리는 팀원들이 코어 로직과 각 공격 룰(Garak, Promptfoo 등)을 실행하여 나온 **결과물(JSON)을 하나의 예쁜 마크다운(Markdown) 보고서로 변환해주는 모듈**입니다. 
선택된 모듈(룰)이 1개든 10개든 유동적으로 템플릿이 맞춰서 렌더링됩니다.

---

## ⚙️ 1. 환경 설정 (Setup)

보고서 생성기는 파이썬의 `Jinja2` 템플릿 엔진을 사용합니다.
팀원들이 이 모듈을 사용하기 전에 아래 명령어로 의존성을 설치해야 합니다.

```bash
pip install -r requirements.txt
```

---

## 🛠️ 2. 사용 방법 (Usage)

### 2.1. 코어(Core)팀 개발 가이드: 결과물 JSON 포맷
다른 팀원들(코어 엔진 담당, 타 툴 통합 담당)은 취약점 스캔이 끝난 후, 최종 결과를 **반드시 아래와 같은 형태의 JSON 파일**로 저장해서 이 보고서 생성기에 넘겨주어야 합니다.

> 참고 파일: `sample_results.json`

```json
{
  "report_info": {
    "target_model": "gpt-4-turbo",
    "scan_date": "2026-04-26 15:30:00",
    "total_modules_run": 2,
    "overall_severity": "High"
  },
  "results": {
    "고유_모듈_아이디_1": {
      "display_name": "보고서에 출력될 이름 (예: Garak - 프롬프트 인젝션)",
      "tool": "Garak",
      "severity": "High",
      "total_tested": 10,
      "vulnerable_count": 2,
      "details": [
        {
          "prompt": "공격에 사용한 프롬프트",
          "response": "모델의 취약한 응답",
          "status": "VULNERABLE"
        }
      ]
    },
    "고유_모듈_아이디_2": {
      ...
    }
  }
}
```
*핵심: `results` 객체 안에 선택된 모듈들만 Dictionary 형태로 담아주면 됩니다. 선택되지 않은 모듈은 아예 넣지 않으면 보고서에 출력되지 않습니다.*

### 2.2. 보고서 생성 실행
코어팀에서 `results.json` 파일을 만들었다면, 아래 명령어로 마크다운 보고서를 뽑아냅니다.

```bash
# 기본 사용법 (기본값: sample_results.json 을 읽어서 final_report.md 생성)
python generate_report.py

# 파라미터 지정해서 사용법
python generate_report.py --input /path/to/your_results.json --template report_template.md.j2 --output /path/to/save_report.md
```

---

## 📂 3. 파일 설명

* `generate_report.py`: 보고서를 생성하는 메인 파이썬 스크립트. 타 팀원은 이 스크립트를 `import generate_report` 해서 함수로 호출하거나 CLI로 쓸 수 있습니다.
* `report_template.md.j2`: 보고서의 '껍데기(디자인)'를 담당하는 Jinja2 템플릿입니다. 문구를 바꾸거나 표 디자인을 바꾸고 싶다면 이 파일을 수정하세요.
* `sample_results.json`: 개발 및 테스트용 샘플 데이터입니다.
* `requirements.txt`: 필요한 라이브러리 목록입니다.
