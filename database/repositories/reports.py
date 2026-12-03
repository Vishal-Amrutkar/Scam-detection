"""
Reports repository for database operations related to user reports.
"""

from database.connection import execute_query, get_connection, close_connection


def create_report(record_id, user_id, description):
    """
    Create a new report.

    Args:
        record_id: Scan record ID being reported
        user_id: User ID submitting the report
        description: Problem description

    Returns:
        int: ID of created report
    """
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO reports (record_id, user_id, description, status)
            VALUES (%s, %s, %s, 'Pending')
            """,
            (record_id, user_id, description)
        )
        report_id = cursor.lastrowid
        connection.commit()
        return report_id

    except Exception as e:
        if connection:
            connection.rollback()
        raise Exception(f"Failed to create report: {str(e)}")
    finally:
        close_connection(connection)


def get_report_by_id(report_id):
    """
    Get report by ID.

    Args:
        report_id: Report ID

    Returns:
        dict with report data or None if not found
    """
    query = """
        SELECT report_id, record_id, user_id, description, status,
               created_at, reviewed_at
        FROM reports
        WHERE report_id = %s
    """
    result = execute_query(query, (report_id,), fetch=True)
    if result:
        row = result[0]
        return {
            'report_id': row[0],
            'record_id': row[1],
            'user_id': row[2],
            'description': row[3],
            'status': row[4],
            'created_at': row[5],
            'reviewed_at': row[6]
        }
    return None


def get_reports_by_user(user_id, limit=50, offset=0):
    """
    Get reports submitted by a user.

    Args:
        user_id: User ID
        limit: Maximum number of results
        offset: Offset for pagination

    Returns:
        list of dicts with report data
    """
    query = """
        SELECT report_id, record_id, description, status, created_at
        FROM reports
        WHERE user_id = %s
        ORDER BY created_at DESC
        LIMIT %s OFFSET %s
    """
    result = execute_query(query, (user_id, limit, offset), fetch=True)
    return [
        {
            'report_id': row[0],
            'record_id': row[1],
            'description': row[2],
            'status': row[3],
            'created_at': row[4]
        }
        for row in result
    ]


def get_all_reports(status=None, limit=50, offset=0):
    """
    Get all reports (for admin).

    Args:
        status: Filter by status (optional)
        limit: Maximum number of results
        offset: Offset for pagination

    Returns:
        list of dicts with report data
    """
    if status:
        query = """
            SELECT report_id, record_id, user_id, description, status,
                   created_at, reviewed_at
            FROM reports
            WHERE status = %s
            ORDER BY created_at ASC
            LIMIT %s OFFSET %s
        """
        result = execute_query(query, (status, limit, offset), fetch=True)
    else:
        query = """
            SELECT report_id, record_id, user_id, description, status,
                   created_at, reviewed_at
            FROM reports
            ORDER BY created_at ASC
            LIMIT %s OFFSET %s
        """
        result = execute_query(query, (limit, offset), fetch=True)

    return [
        {
            'report_id': row[0],
            'record_id': row[1],
            'user_id': row[2],
            'description': row[3],
            'status': row[4],
            'created_at': row[5],
            'reviewed_at': row[6]
        }
        for row in result
    ]


def update_report_status(report_id, status, admin_response=None):
    """
    Update report status.

    Args:
        report_id: Report ID
        status: New status ('Pending', 'Reviewed', 'Accepted', 'Rejected')
        admin_response: Optional admin response

    Returns:
        int: Number of affected rows
    """
    if admin_response:
        query = """
            UPDATE reports
            SET status = %s, reviewed_at = CURRENT_TIMESTAMP
            WHERE report_id = %s
        """
        return execute_query(query, (status, report_id))
    else:
        query = """
            UPDATE reports
            SET status = %s
            WHERE report_id = %s
        """
        return execute_query(query, (status, report_id))


def delete_report(report_id):
    """
    Delete a report.

    Args:
        report_id: Report ID

    Returns:
        int: Number of affected rows
    """
    query = """
        DELETE FROM reports
        WHERE report_id = %s
    """
    return execute_query(query, (report_id,))
