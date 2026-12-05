# Лаба 5. Jenkins

## Сборка и тесты
Команды, что делала я

```sh
cd HW-5
python3 -m venv .venv
.venv/bin/pip install -r requirements-ci.txt
mkdir -p dist
python3 -m zipapp app -m "main:main" -o dist/app.pyz
.venv/bin/python -m pytest -q tests --alluredir=reports/allure
```

## Запуск в Jenkins

```sh
JENKINS_URL=http://127.0.0.1:19810
curl -fsS -u labadmin -X POST -w 'HTTP %{http_code}\n' "$JENKINS_URL/job/hw5-build/build"
```

`HTTP 201` означает, что сборка в очереди

Проверить последние запуски обеих jobs:

```sh
curl -fsS -u labadmin -w '\n' \
  "$JENKINS_URL/job/hw5-build/lastBuild/api/json?tree=fullDisplayName,building,result" \
  "$JENKINS_URL/job/hw5-deploy/lastBuild/api/json?tree=fullDisplayName,building,result"
```


## Проверка на хосте деплоя

```sh
systemctl --user is-active lab5         
# active
curl -fsS http://127.0.0.1:8080/health  
# {"status":"UP"}
```

Остановка локального стенда — `colima stop mipt-hw5`.
