# instagram-python-basic

**Python 기초 강의**의 실습 코드베이스입니다. 인스타그램 도메인(회원·게시물·댓글)을 소재로, 순수 Python 만으로 변수부터 함수형·객체지향·예외·테스트까지 한 걸음씩 다집니다.

이 저장소는 외부 라이브러리 없이 **표준 라이브러리까지의 순수 Python** 으로만 구성됩니다. (FastAPI·Pandas 같은 후속 과목 도구는 등장하지 않아요.)

---

## 요구사항

| 도구 | 버전 |
|------|------|
| **Python** | 3.14 이상 |
| **uv** (패키지·환경 관리) | 0.11 이상 |

uv 가 없다면 먼저 설치하세요:

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

---

## 시작하기

```bash
# 1) 저장소 받기
git clone https://github.com/soongu/instagram-python-basic.git
cd instagram-python-basic

# 2) 환경 구성 (uv 가 Python 3.14 + 의존성을 자동으로 맞춰줘요)
uv sync
```

---

## 모듈별 실습 시작점 (브랜치)

각 모듈의 코드는 **별도 브랜치**에 들어 있습니다. 한 브랜치는 그 모듈의 코드만 담은 **독립 실습 시작점**이에요. 배우고 싶은 모듈을 체크아웃하세요.

```bash
# 예: 함수형(C-2) 모듈 코드로 이동
git checkout c2-functional

# 다시 깨끗한 시작점으로
git checkout main
```

| 브랜치 | 모듈 | 주제 |
|--------|:----:|------|
| `main` | — | 빈 시작 스캐폴드 (uv 프로젝트 골격) |
| `a0-dev-env` | A-0 | 개발 환경 구축 (Python·uv·VS Code) |
| `a1-hello-uv` | A-1 | 변수와 입출력 — Python 첫 대화 |
| `a2-operators-strings` | A-2 | 연산과 문자열 |
| `a3-control-flow` | A-3 | 흐름 제어 (`if`·`for`·`while`) |
| `b1-list-tuple` | B-1 | 리스트와 튜플 |
| `b2-dict-set` | B-2 | 딕셔너리와 집합 |
| `b3-comprehension` | B-3 | 컴프리헨션 |
| `c1-functions` | C-1 | 함수 (`def`·매개변수·스코프) |
| `c2-functional` | C-2 | 함수형 (람다·`map`/`filter`/`sorted`·클로저) |

> 브랜치는 권장 학습 순서대로 나열돼 있어요: A-0 → A-1 → A-2 → A-3 → B-1 → B-2 → B-3 → C-1 → C-2.

---

## 실행하기

코드는 `src/` 아래 모듈별 폴더에 있습니다. `uv run` 으로 바로 실행하세요.

```bash
# 예: C-2 의 고차 함수 데모 실행
uv run python src/c_functions/c2_higher_order.py

# 예: C-1 의 첫 함수 데모 실행
uv run python src/c_functions/c1_intro.py
```

VS Code 를 쓴다면, 파일을 열고 우측 상단 **▶ (Run Python File)** 버튼으로도 같은 결과를 볼 수 있어요. (인터프리터는 `.venv` 를 선택)

각 폴더 구성:

| 폴더 | 모듈군 | 담긴 것 |
|------|:------:|--------|
| `src/a_intro/` | A | 입문 — 변수·문자열·흐름 제어 실습 스크립트 |
| `src/b_structures/` | B | 자료구조 — 리스트·딕셔너리·집합·컴프리헨션 |
| `src/c_functions/` | C | 함수 — 함수·함수형 |
| `src/instagram/` | D~ | 인스타그램 도메인 패키지 (이후 모듈에서 성장) |

> 파일 이름 끝에 `_solution` 이 붙은 건 그 모듈 과제의 예시 답안이에요. 직접 풀어본 뒤 비교해 보세요.

---

## 테스트 돌리기

함수가 등장하는 C 모듈부터는 `pytest` 로 동작을 검증할 수 있습니다.

```bash
# 현재 브랜치의 모든 테스트
uv run pytest

# 특정 파일만
uv run pytest tests/test_c2_functional.py

# 조용히 / 자세히
uv run pytest -q
uv run pytest -v
```

---

## 프로젝트 구조 한눈에

```
instagram-python-basic/
├── pyproject.toml        # 프로젝트 메타데이터 + 개발 의존성(pytest)
├── uv.lock              # 재현 가능한 잠금 파일
├── .python-version      # Python 3.14 고정
├── src/                 # 실습 소스 (모듈 진행에 따라 성장)
│   ├── a_intro/
│   ├── b_structures/
│   ├── c_functions/
│   └── instagram/
└── tests/               # pytest 검증 (C 모듈부터)
```

즐겁게 배워요! 🌟
