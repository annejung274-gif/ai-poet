# 인공지능 시인

Streamlit과 LangChain의 `ChatOpenAI`를 이용해 주제, 분위기, 형식에 맞는 한국어 시를 생성하는 과제용 앱입니다. LMS에 첨부된 `main.py` 예제를 바탕으로 입력 검증, 분위기·형식 선택, 오류 안내, 비밀키 보호, 화면 디자인을 추가했습니다.

## 실행

```bash
python -m pip install -r requirements.txt
streamlit run main.py
```

실행 전에 OpenAI API 키를 환경 변수 `OPENAI_API_KEY`로 설정하거나, 로컬에서 `.streamlit/secrets.toml` 파일에 다음처럼 저장하세요.

```toml
OPENAI_API_KEY = "여기에_본인의_API_키"
```

키가 들어 있는 `.env` 또는 `secrets.toml`은 GitHub에 올리지 마세요. `.gitignore`에 등록되어 있습니다.

## Streamlit Community Cloud 배포

1. 이 폴더의 파일을 본인 GitHub 저장소에 올립니다.
2. Streamlit Community Cloud에서 해당 저장소와 `main.py`를 선택해 앱을 배포합니다.
3. 앱 설정의 Secrets에 `OPENAI_API_KEY = "본인의_키"`를 등록합니다.
4. 공개된 앱 주소를 열어 시 생성 기능을 확인합니다.
5. 과제 안내에 맞는 주소 형식(`aipoet학번.streamlit.app`)을 지정할 수 있는지 배포 설정에서 확인한 뒤, 실제 발급된 앱 URL을 LMS에 제출합니다.

배포 URL과 GitHub 저장소는 본인의 계정에서 생성해야 합니다. 이 프로젝트에는 API 키가 포함되어 있지 않습니다.
