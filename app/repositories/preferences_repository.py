from uuid import UUID
from typing import Optional
from app.database import get_db
from app.models.preferences import NotificationPreferences

WRITABLE_COLUMNS = ("email_enabled", "sms_enabled", "push_enabled", "frequency")
RETURNING_COLUMNS = (
    "user_id, tenant_id, email_enabled, sms_enabled, push_enabled, frequency, version"
)


def get_preferences_by_user(user_id: UUID) -> Optional[NotificationPreferences]:
    with get_db() as conn:
        with conn.cursor() as cur:
            cur.execute(
                f"SELECT {RETURNING_COLUMNS} "
                "FROM notification_preferences WHERE user_id = %s",
                (str(user_id),),
            )
            row = cur.fetchone()
            if not row:
                return None
            return NotificationPreferences(**row)


def update_preferences(
    user_id: UUID, updates: dict, expected_version: int
) -> Optional[NotificationPreferences]:
    columns = [column for column in WRITABLE_COLUMNS if column in updates]
    if not columns:
        return None

    set_clauses = ", ".join(f"{column} = %s" for column in columns)
    values = [updates[column] for column in columns]

    with get_db() as conn:
        with conn.cursor() as cur:
            cur.execute(
                f"UPDATE notification_preferences SET {set_clauses}, version = version + 1, updated_at = NOW() "
                f"WHERE user_id = %s AND version = %s "
                f"RETURNING {RETURNING_COLUMNS}",
                values + [str(user_id), expected_version],
            )
            row = cur.fetchone()
            if not row:
                return None
            return NotificationPreferences(**row)
