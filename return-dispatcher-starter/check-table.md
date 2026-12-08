# Сверка маршрутов

Маршруты модели получены при фактической обработке через Yandex AI Studio и сохранены в SQLite. Эталон взят из задания и не используется приложением для выбора маршрута. Все итоговые решения подтверждены пользователем в роли менеджера.

| Обращение | Эталон | Маршрут агента | Итог менеджера | Сверка агента с эталоном |
|---|---|---|---|---|
| RC-6001 | RECOMMEND_APPROVE | RECOMMEND_APPROVE | RECOMMEND_APPROVE | Совпадает |
| RC-6002 | RECOMMEND_DENY | RECOMMEND_DENY | RECOMMEND_DENY | Совпадает |
| RC-6003 | NEED_MORE_INFORMATION | NEED_MORE_INFORMATION | NEED_MORE_INFORMATION | Совпадает |
| RC-6004 | MANUAL_REVIEW | MANUAL_REVIEW | MANUAL_REVIEW | Совпадает |
| RC-6005 | DUPLICATE_OR_PROCESSED | DUPLICATE_OR_PROCESSED | DUPLICATE_OR_PROCESSED | Совпадает |
| RC-6006 | RECOMMEND_APPROVE | RECOMMEND_APPROVE | RECOMMEND_APPROVE | Совпадает |
| RC-6007 | RECOMMEND_APPROVE | RECOMMEND_APPROVE | RECOMMEND_APPROVE | Совпадает |
| RC-6008 | RECOMMEND_APPROVE | NEED_MORE_INFORMATION | RECOMMEND_APPROVE | Расхождение |
| RC-6009 | RECOMMEND_DENY | RECOMMEND_DENY | RECOMMEND_DENY | Совпадает |
| RC-6010 | DUPLICATE_OR_PROCESSED | DUPLICATE_OR_PROCESSED | DUPLICATE_OR_PROCESSED | Совпадает |
| RC-6011 | RECOMMEND_DENY | RECOMMEND_DENY | RECOMMEND_DENY | Совпадает |
| RC-6012 | MANUAL_REVIEW | MANUAL_REVIEW | MANUAL_REVIEW | Совпадает |
| RC-6013 | RECOMMEND_DENY | RECOMMEND_DENY | RECOMMEND_DENY | Совпадает |
| RC-6014 | NEED_MORE_INFORMATION | NEED_MORE_INFORMATION | NEED_MORE_INFORMATION | Совпадает |
| RC-6015 | DUPLICATE_OR_PROCESSED | DUPLICATE_OR_PROCESSED | DUPLICATE_OR_PROCESSED | Совпадает |
| RC-6016 | RECOMMEND_APPROVE | RECOMMEND_APPROVE | RECOMMEND_APPROVE | Совпадает |

Маршрут модели совпал с эталоном в 15 из 16 случаев; все 16 итоговых решений менеджера совпали с эталоном. В RC-6008 модель ошибочно запросила срок, хотя от доставки до обращения прошло 6 дней; менеджер изменил маршрут. Совпадение маршрута не гарантирует правильность черновика или фактов: замечания и исходные ответы сохранены в [case-results.md](case-results.md).
