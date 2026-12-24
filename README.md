# Simple Flask App

Aplikacja dydaktyczna wyświetlająca imię i wiadomość w różnych formatach dla zajęć
o Continuous Integration, Continuous Delivery i Continuous Deployment.

- Środowisko wirtualne Pythona (`venv`):

~~~bash
python -m venv .venv
source .venv/Scripts/activate
make deps
~~~

- Uruchamianie aplikacji, lintera i testów (Single Project Entry Point – `Makefile`):

~~~bash
make lint
make test
make run
make test_smoke
~~~

- Budowanie i uruchamianie kontenera Docker:

~~~bash
make docker_build
make docker_run
~~~

- CI/CD:
  - Integracja i testy automatyczne: **CircleCI** (`.circleci/config.yml`)
  - Rejestr obrazów: **Docker Hub** (`babla29/hello-world-printer`)
  - Automatyczne wdrażanie (CD): **Azure Container Apps**
