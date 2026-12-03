"""
Scan history repository for database operations related to scans.
"""

import json
from database.connection import execute_query, get_connection, close_connection


def create_scan(user_id, service_id, channel, sender, input_type, content,
                result, risk_score, risk_level, explanation, indicators=None):
    """
    Create a new scan record with risk assessment and indicators.

    Args:
        user_id: User ID
        service_id: Detection service ID
        channel: 'WhatsApp', 'SMS', 'Email', or 'URL'
        sender: Optional sender
        input_type: 'TEXT' or 'URL'
        content: Submitted message or URL text
        result: 'Legitimate' or 'Suspicious'
        risk_score: Risk score (0 to 1)
        risk_level: 'Low', 'Medium', or 'High'
        explanation: Explanation text
        indicators: List of dicts with 'indicator_type' and 'indicator_value'

    Returns:
        int: ID of created scan record
    """
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        # Insert scan record
        cursor.execute(
            """
            INSERT INTO scan_records (user_id, service_id, channel, sender,
                                       input_type, content)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (user_id, service_id, channel, sender, input_type, content)
        )
        record_id = cursor.lastrowid

        # Insert risk assessment
        cursor.execute(
            """
            INSERT INTO risk_assessments (record_id, result, risk_score,
                                           risk_level, explanation)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (record_id, result, risk_score, risk_level, explanation)
        )

        # Insert indicators
        if indicators:
            for ind in indicators:
                cursor.execute(
                    """
                    INSERT INTO indicators (record_id, indicator_type,
                                             indicator_value)
                    VALUES (%s, %s, %s)
                    """,
                    (record_id, ind.get('indicator_type', ''),
                     ind.get('indicator_value', ''))
                )

        connection.commit()
        return record_id

    except Exception as e:
        if connection:
            connection.rollback()
        raise Exception(f"Failed to create scan: {str(e)}")
    finally:
        close_connection(connection)


def get_scan_by_id(record_id):
    """
    Get scan record by ID with risk assessment.

    Args:
        record_id: Scan record ID

    Returns:
        dict with scan data or None if not found
    """
    query = """
        SELECT sr.record_id, sr.user_id, sr.service_id, sr.channel,
               sr.sender, sr.input_type, sr.content, sr.created_at,
               ra.assessment_id, ra.result, ra.risk_score, ra.risk_level,
               ra.explanation, ra.assessed_at
        FROM scan_records sr
        LEFT JOIN risk_assessments ra ON sr.record_id = ra.record_id
        WHERE sr.record_id = %s
    """
    result = execute_query(query, (record_id,), fetch=True)
    if result:
        row = result[0]
        # Get indicators
        indicators = get_indicators_by_record(record_id)
        return {
            'record_id': row[0],
            'user_id': row[1],
            'service_id': row[2],
            'channel': row[3],
            'sender': row[4],
            'input_type': row[5],
            'content': row[6],
            'created_at': row[7],
            'assessment_id': row[8],
            'result': row[9],
            'risk_score': float(row[10]) if row[10] is not None else None,
            'risk_level': row[11],
            'explanation': row[12],
            'assessed_at': row[13],
            'indicators': indicators
        }
    return None


def get_scans_by_user(user_id, limit=50, offset=0):
    """
    Get scans for a user.

    Args:
        user_id: User ID
        limit: Maximum number of results
        offset: Offset for pagination

    Returns:
        list of dicts with scan data
    """
    query = """
        SELECT sr.record_id, sr.user_id, sr.channel, sr.sender,
               sr.input_type, sr.content, sr.created_at,
               ra.result, ra.risk_level
        FROM scan_records sr
        LEFT JOIN risk_assessments ra ON sr.record_id = ra.record_id
        WHERE sr.user_id = %s
        ORDER BY sr.created_at DESC
        LIMIT %s OFFSET %s
    """
    result = execute_query(query, (user_id, limit, offset), fetch=True)
    return [
        {
            'record_id': row[0],
            'user_id': row[1],
            'channel': row[2],
            'sender': row[3],
            'input_type': row[4],
            'content': row[5],
            'created_at': row[6],
            'result': row[7],
            'risk_level': row[8]
        }
        for row in result
    ]


def get_all_scans(limit=50, offset=0):
    """
    Get all scans (for admin).

    Args:
        limit: Maximum number of results
        offset: Offset for pagination

    Returns:
        list of dicts with scan data
    """
    query = """
        SELECT sr.record_id, sr.user_id, sr.channel, sr.sender,
               sr.input_type, sr.content, sr.created_at,
               ra.result, ra.risk_level
        FROM scan_records sr
        LEFT JOIN risk_assessments ra ON sr.record_id = ra.record_id
        ORDER BY sr.created_at DESC
        LIMIT %s OFFSET %s
    """
    result = execute_query(query, (limit, offset), fetch=True)
    return [
        {
            'record_id': row[0],
            'user_id': row[1],
            'channel': row[2],
            'sender': row[3],
            'input_type': row[4],
            'content': row[5],
            'created_at': row[6],
            'result': row[7],
            'risk_level': row[8]
        }
        for row in result
    ]


def get_indicators_by_record(record_id):
    """
    Get indicators for a scan record.

    Args:
        record_id: Scan record ID

    Returns:
        list of dicts with indicator data
    """
    query = """
        SELECT indicator_id, indicator_type, indicator_value, detected_at
        FROM indicators
        WHERE record_id = %s
    """
    result = execute_query(query, (record_id,), fetch=True)
    return [
        {
            'indicator_id': row[0],
            'indicator_type': row[1],
            'indicator_value': row[2],
            'detected_at': row[3]
        }
        for row in result
    ]


def delete_scan(record_id):
    """
    Delete a scan record and its associated data.

    Args:
        record_id: Scan record ID

    Returns:
        int: Number of affected rows
    """
    query = """
        DELETE FROM scan_records
        WHERE record_id = %s
    """
    return execute_query(query, (record_id,))
