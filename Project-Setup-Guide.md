> Development Environment Guide가 일반적인 개발 환경 설정을 위한 가이드라면, 이 문서는 특정 프로젝트에 맞춘 설정 방법을 안내합니다.

# 추가설치 필요한 오픈소스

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

# 필요한 사전지식

## git clone 방법
-   이 프로젝트는 아직 github 원격저장소를 clone하셔야 사용이 가능합니다. 따라서 git clone 명령얼 사용법을 이해하셔야 합니다. 특히 원격저장소의 주소 url을 복사하지 위해서 HTTPS와 SSH 중 선택을 할 줄 알아야 합니다. (주로 HTTPS 이용) 

## Python 가상환경
- 이 프로젝트에서는 Python 가상환경을 사용하여 패키지 관리를 효율적으로 수행합니다. 가상환경을 설정하는 방법에 대한 이해가 필요합니다. 그래서 requirements.txt를 이용해서 패키지를 설치하는 방법을 이해하셔야 합니다.

## .env 파일을 이용한 환경변수 설정
- 이 프로젝트에서는 .env 파일을 사용하여 환경변수를 설정합니다. 이 파일을 통해 API 키, 데이터베이스 연결 정보 등 민감한 정보를 관리할 수 있습니다. .env 파일의 예시는 .env.example 파일을 참고하시기 바라면 .env.example을 복사하여 .env 파일을 생성하시면 됩니다.

