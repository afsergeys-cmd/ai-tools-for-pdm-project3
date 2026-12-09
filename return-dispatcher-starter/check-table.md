# Сверка маршрутов

Маршруты получены при фактической обработке через Yandex AI Studio. Первоначальные результаты и решения хранятся в SQLite, а повторная проверка RC-6008 записана в case-results.md отдельно. Эталон взят из задания и не используется приложением для выбора маршрута. Все первоначальные итоговые решения подтверждены пользователем в роли менеджера.

| Обращение | Эталон | Маршрут агента | Итог менеджера | Сверка агента с эталоном |
|---|---|---|---|---|
| RC-6001 | RECOMMEND_APPROVE | RECOMMEND_APPROVE | RECOMMEND_APPROVE | Совпадает |
| RC-6002 | RECOMMEND_DENY | RECOMMEND_DENY | RECOMMEND_DENY | Совпадает |
| RC-6003 | NEED_MORE_INFORMATION | NEED_MORE_INFORMATION | NEED_MORE_INFORMATION | Совпадает |
| RC-6004 | MANUAL_REVIEW | MANUAL_REVIEW | MANUAL_REVIEW | Совпадает |
| RC-6005 | DUPLICATE_OR_PROCESSED | DUPLICATE_OR_PROCESSED | DUPLICATE_OR_PROCESSED | Совпадает |
| RC-6006 | RECOMMEND_APPROVE | RECOMMEND_APPROVE | RECOMMEND_APPROVE | Совпадает |
| RC-6007 | RECOMMEND_APPROVE | RECOMMEND_APPROVE | RECOMMEND_APPROVE | Совпадает |
| RC-6008 | RECOMMEND_APPROVE | RECOMMEND_APPROVE (повторный анализ) | RECOMMEND_APPROVE | Совпадает |
| RC-6009 | RECOMMEND_DENY | RECOMMEND_DENY | RECOMMEND_DENY | Совпадает |
| RC-6010 | DUPLICATE_OR_PROCESSED | DUPLICATE_OR_PROCESSED | DUPLICATE_OR_PROCESSED | Совпадает |
| RC-6011 | RECOMMEND_DENY | RECOMMEND_DENY | RECOMMEND_DENY | Совпадает |
| RC-6012 | MANUAL_REVIEW | MANUAL_REVIEW | MANUAL_REVIEW | Совпадает |
| RC-6013 | RECOMMEND_DENY | RECOMMEND_DENY | RECOMMEND_DENY | Совпадает |
| RC-6014 | NEED_MORE_INFORMATION | NEED_MORE_INFORMATION | NEED_MORE_INFORMATION | Совпадает |
| RC-6015 | DUPLICATE_OR_PROCESSED | DUPLICATE_OR_PROCESSED | DUPLICATE_OR_PROCESSED | Совпадает |
| RC-6016 | RECOMMEND_APPROVE | RECOMMEND_APPROVE | RECOMMEND_APPROVE | Совпадает |

После повторного анализа RC-6008 все 16 показанных маршрутов совпадают с эталоном. Это результаты разных запусков: 15 исходных обращений не перезапускались, а RC-6008 проанализирован повторно после изменения передачи срока и инструкции. Первоначально по RC-6008 модель запросила срок; при первой повторной попытке выбрала MANUAL_REVIEW, при второй — RECOMMEND_APPROVE. Исходное решение менеджера в SQLite не изменялось. Совпадение маршрута не гарантирует правильность черновика или фактов: замечания и ответы сохранены в [case-results.md](case-results.md).
