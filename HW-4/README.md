# Лаба 4. Запуск приложения из HW-2 в Kubernetes

## Запуск

Из корня репозитория (что делала я)

```sh
cd HW-4
python3.11 -m venv .venv
. .venv/bin/activate
python -m pip install ansible-core==2.19.15
ansible-playbook -i localhost, playbook.yml
```

## Проверка

```sh
kubectl --context lab4 -n lab4 get deployment,pods,service
kubectl --context lab4 -n lab4 port-forward svc/lab2-app 18080:8080
```

У Deployment должно быть `READY 2/2`

```sh
curl -i http://127.0.0.1:18080/health
curl -sS http://127.0.0.1:18080/
```

`/health` возвращает HTTP 200 и `{"status":"UP"}`, а `/` — страницу «Приложение работает»

![Две готовые реплики в Kubernetes](evidence/2.png)

![Ответы приложения на запросы curl](evidence/1.png)
