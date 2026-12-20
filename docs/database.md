# Логическая схема базы данных

```mermaid
erDiagram
  AUTH_USER o|--o{ HISTORY : "пользователь"
  AUTH_USER o|--o{ PRESETS : "владелец"
  PRESETS o|--o{ HISTORY : "пресет"

  AUTH_USER {
    int id PK
    varchar username
    varchar password
  }
  PRESETS {
    bigint id PK
    varchar name
    int user_id FK
    int pixel_size
    int colors
    int brightness
    int contrast
    int saturation
  }
  HISTORY {
    bigint id PK
    varchar filename
    varchar original
    varchar result
    int pixel_size
    int colors
    int brightness
    int contrast
    int saturation
    int user_id FK
    bigint preset_id FK
    timestamp created_at
  }
```

Параметры преобразования хранятся в history независимо от пресета,
поэтому последующее изменение пресета не изменяет старые записи.
`user_id` и `preset_id` могут быть NULL.

Полная модель пользователей создаётся Django Auth автоматически;
здесь показаны только основные поля, необходимые для понимания связей.
