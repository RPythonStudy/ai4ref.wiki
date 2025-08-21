# AI4REF 개발환경구축

## 운영체제
- WSL2/Ubuntu 환경에서 개발을 진행하고 있습니다.
- 이 프로젝트는 Windows 운영체제에서는 실행가능한지 테스트가 되지 않거나 부족할 수 있어 공동개발자나 사용자들은 최소 WSL2/Ubuntu로 진행하시는 것이 좋습니다.
- WSL2/Ubuntu의 설치는 링크를 참고하셔도 됩니다. (https://benkorea.github.io/NMIQ/posts/tools/wsl2_ubuntu.html)

## Python
- 프로젝트 폴더의 .python-version 파일로도 확인하시면 됩니다. (현재 3.13.5)
- WSL2/Ubuntu 환경에서 Python의 설치는 pyenv를 사용하여 설치할 것을 추천합니다. 이를 사용하면 여러 버전의 Python을 쉽게 관리할 수 있습니다.  pyenv를 이용한 원하는 버전의 Python 설치는 링크를 참고하셔도 됩니다. (https://rpythonstudy.github.io/website/posts/Python/install/Python_setup.html)

## VS Code
- 연구회에서 제안하는 Python IDE (통합개발환경)입니다. MS Soft 회사의 제품인지라 Windows 운영체제에서 원할히 구동됩니다. 따라서 예외적으로 Windows 운영체제에 설치하고 WSL2에 설치된 프로젝트를 개발하는 방향이 현재단계에서 제일 바람직하다고 생각됩니다. 설치는 링크를 참고하셔도 됩니다. (https://rpythonstudy.github.io/website/posts/Python/install/VSCode_setup.html)

## Git
-  개발중인 프로젝트의 버전관리 툴이자 사용자들이 clone을 통해 소스코드를 다운로드하여 사용할 수 있는 툴입니다.
- 설치는 링크를 참고하셔도 됩니다. (https://rpythonstudy.github.io/website/posts/tools/git/git_install.html)

## Docker
- WSL2/Ubuntu 환경에서 Docker를 사용하여 컨테이너 기반의 개발 환경을 구축할 수 있습니다.
- 이 프로젝트에서는 PostgreSQL 데이터베이스를 Docker 컨테이너로 설치하여 사용하고 있습니다.
- Docker를 설치하고 설정하는 방법은 링크를 참고하셔도 됩니다. (https://benkorea.github.io/NMIQ/posts/tools/docker.html)

## Docker Compose
- Docker Compose를 사용하면 여러 개의 Docker 컨테이너를 정의하고 관리할 수 있습니다.
- 이 프로젝트에서는 Docker Compose를 사용하여 PostgreSQL 데이터베이스를 설치하여 사용하고 있습니다.
- 따라서 Docker Compose가 설치되어 있어야 합니다. 설치는 위 Docker 설치 링크를 참고하셔도 됩니다.

## Zotero
-  우리기관에서 제공하는 EndNote는 API를 제공하지 않아서 자동화가 되지 않으므로 이 프로젝트에서는 사용할 수 없습니다.
- 서지프로그램 중 자동화에 가장 유리한 것은 오픈소스이면서 web API를 제공하는 Zotero 웹서버기반의 서지관리프로그램이며 이 프로젝트에 꼭 필요합니다.
- 웹서버는 (https://www.zotero.org/)에 가입을 하면 사용이 가능하면, 로컬은 해당사이트에서 다운로드 해서 설치하시면 됩니다.
- [이 프로젝트를 위한 user id와 api key를 구하는 방법은 링크를 참조하시면 됩니다.](zotero.md)

## 필요한 사전지식

### git clone 방법
-   이 프로젝트는 아직 github 원격저장소를 clone하셔야 사용이 가능합니다. 따라서 git clone 명령얼 사용법을 이해하셔야 합니다. 특히 원격저장소의 주소 url을 복사하지 위해서 HTTPS와 SSH 중 선택을 할 줄 알아야 합니다. (주로 HTTPS 이용) 

### Python 가상환경
- 이 프로젝트에서는 Python 가상환경을 사용하여 패키지 관리를 효율적으로 수행합니다. 가상환경을 설정하는 방법에 대한 이해가 필요합니다. 그래서 requirements.txt를 이용해서 패키지를 설치하는 방법을 이해하셔야 합니다.

### .env 파일을 이용한 환경변수 설정
- 이 프로젝트에서는 .env 파일을 사용하여 환경변수를 설정합니다. 이 파일을 통해 API 키, 데이터베이스 연결 정보 등 민감한 정보를 관리할 수 있습니다. .env 파일의 예시는 .env.example 파일을 참고하시기 바라면 .env.example을 복사하여 .env 파일을 생성하시면 됩니다.
