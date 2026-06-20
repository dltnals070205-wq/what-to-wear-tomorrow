# 내일 뭐 입지?

AI 맞춤형 패션 코디네이터 프로토타입입니다.

## GitHub Pages 배포

GitHub Pages는 정적 사이트만 실행할 수 있으므로 `index.html`이 배포용 버전입니다.

1. GitHub 저장소에 이 프로젝트를 push합니다.
2. 저장소의 `Settings` > `Pages`로 이동합니다.
3. `Build and deployment`에서 `Deploy from a branch`를 선택합니다.
4. Branch를 `main`, 폴더를 `/root`로 지정하고 저장합니다.
5. 몇 분 뒤 표시되는 Pages URL로 접속합니다.

## 로컬에서 정적 버전 열기

`index.html`을 브라우저로 열면 바로 실행됩니다.

## Streamlit 버전 실행

```powershell
pip install -r requirements.txt
streamlit run app.py
```

Streamlit 버전은 Python 서버가 필요하므로 GitHub Pages가 아니라 Streamlit Community Cloud 같은 서비스에 배포해야 합니다.
