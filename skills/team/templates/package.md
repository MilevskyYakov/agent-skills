# Пакет /team

Заполняйте в существующем Issue/PR/evidence, не создавая второй реестр. Поля можно встроить в формат проекта. Неизвестное обозначайте явно; ссылки не заменяют нигде не записанные решения.

## Цель, решения и полномочия

- Исходный запрос, явно названные проекты, конечный пользовательский результат.
- Принятые решения и их причины; предложения отдельно; non-goals.
- Разрешённый этап, источник явного запуска, write/publication targets, merge/close scope.
- Pending/denied/revoked approvals; deploy/runtime/paid/install gates.
- Coordinator/integration owner; выбранные model/provider/reasoning и native механизм; лимит конкуренции.

## Граф и приёмка

Для каждого результата: существующий Issue или согласованный task record, acceptance, dependencies с доказательством снятия, владелец и статус, shared resources, обязательные проверки и prerequisite, release/device boundary. Все исходные acceptance сохраняются; отдельные предложения не становятся задачами пакета.

## Бриф исполнителя

- Роль: implementation или independent review; exact task/outcome и scope.
- Repo/worktree/branch/base SHA; allowed paths; чужие изменения и запреты.
- Spec/Issue/project rules/code pointers плюс недокументированные решения.
- Test commands, независимые expected results, изолированные data/ports/services.
- Разрешённые действия, запреты, условия остановки и возврата blocker без обхода.
- Требуемый возврат: exact SHA/dirty paths, test commands/results, артефакты, остаток/риски; для review — два verdicts и единые findings.
- Не создавать/запускать новые задачи, не расширять scope, не менять модель/approvals/runtime, не публиковать без отдельного права.

## Checkpoint и продолжение

- Последний подтверждённый результат и следующий безопасный шаг.
- Native session/task ID, process/control handle, transcript/artifact paths, живые потомки/владельцы.
- Integration snapshot: repo/base/head/dirty fingerprint; результаты проверок с привязкой к версии.
- Незавершённые/неоднозначные внешние действия; точный target для readback до retry.
- Статус stop/revocation: requested / termination confirmed / unknown; действующее право на resume.
- Остаток acceptance и реальный blocker; уже проверенные no-op/идемпотентные шаги.
- Срок жизни и место evidence; temp не считается durable delivery.

## Финал

По каждому outcome: реализовано, проверено, reviewed, integrated, merged, Issue closed — отдельные состояния с handles. PASS / FAIL / NOT RUN / NOT VERIFIED и причина. Незавершённый mandatory gate не скрывается общим «готово». Следующее действие и граница deploy/rollout.
