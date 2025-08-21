# AI4Ref 프로젝트 설치 가이드

## 사전 준비
- [개발환경구축](development_enviroment_setup.md) 완료

## 저장소 클론
- 프로젝트를 만들고자 하는 폴더 상위에서
```bash
git clone https://github.com/RPythonStudy/ai4ref.git ai4ref
cd ai4ref
```
## Python 가상환경 설정
```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate  # Windows
```

## 패키지 설치
```bash
pip install -r requirements.txt
```

## .env 환경변수설정
```bash
cp .env.example .env
```

## direnv 설치
- 이 프로젝트는 `direnv`를 통해 PYTHONPATH를 자동으로 설정합니다:
```bash
# 1. direnv 설치 (Ubuntu/Debian)
sudo apt install direnv

# 2. ~/.bashrc에 hook 추가
echo 'eval "$(direnv hook bash)"' >> ~/.bashrc
source ~/.bashrc

# 3. 프로젝트 폴더에서 허용
cd /path/to/quarto-website-template
direnv allow
```

## .envrc 파일 설정
```bash
export PYTHONPATH="${PWD}/src"
```

## .vscode/settings.json 설정
- 아래와 같이 생성해 줍니다.
```json
{
    "python.envFile": "${workspaceFolder}/.env",
    "python.defaultInterpreterPath": ".venv/bin/python",
    "python.terminal.activateEnvironment": true
}
```

## 데이터베이스 설치
[PostgreSQL 도커 설치](postgresql.md)를 위해서 프로젝트에서 자동설치스키립트를 만들어두었으니 아래의 명령만 실행하시면 됩니다.
```bash
sudo bash scripts/setup/wsl2_install_postgres.sh
```

## 
