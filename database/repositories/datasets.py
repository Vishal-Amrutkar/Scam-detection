"""
Datasets repository for database operations related to datasets.
"""

from database.connection import execute_query, get_connection, close_connection


def get_all_datasets():
    """
    Get all datasets.

    Returns:
        list of dicts with dataset data
    """
    query = """
        SELECT dataset_id, name, source, approved, is_active, created_at
        FROM datasets
        ORDER BY created_at DESC
    """
    result = execute_query(query, fetch=True)
    return [
        {
            'dataset_id': row[0],
            'name': row[1],
            'source': row[2],
            'approved': row[3],
            'is_active': row[4],
            'created_at': row[5]
        }
        for row in result
    ]


def get_active_dataset():
    """
    Get the currently active dataset.

    Returns:
        dict with dataset data or None if not found
    """
    query = """
        SELECT dataset_id, name, source, approved, is_active, created_at
        FROM datasets
        WHERE is_active = TRUE
        ORDER BY created_at DESC
        LIMIT 1
    """
    result = execute_query(query, fetch=True)
    if result:
        row = result[0]
        return {
            'dataset_id': row[0],
            'name': row[1],
            'source': row[2],
            'approved': row[3],
            'is_active': row[4],
            'created_at': row[5]
        }
    return None


def get_dataset_by_id(dataset_id):
    """
    Get dataset by ID.

    Args:
        dataset_id: Dataset ID

    Returns:
        dict with dataset data or None if not found
    """
    query = """
        SELECT dataset_id, name, source, approved, is_active, created_at
        FROM datasets
        WHERE dataset_id = %s
    """
    result = execute_query(query, (dataset_id,), fetch=True)
    if result:
        row = result[0]
        return {
            'dataset_id': row[0],
            'name': row[1],
            'source': row[2],
            'approved': row[3],
            'is_active': row[4],
            'created_at': row[5]
        }
    return None


def create_dataset(name, source, approved=False, is_active=True):
    """
    Create a new dataset record.

    Args:
        name: Dataset name
        source: Dataset source
        approved: Whether approved for training (default: False)
        is_active: Whether active (default: True)

    Returns:
        dict with created dataset data
    """
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO datasets (name, source, approved, is_active)
            VALUES (%s, %s, %s, %s)
            """,
            (name, source, approved, is_active)
        )
        dataset_id = cursor.lastrowid
        connection.commit()
        return get_dataset_by_id(dataset_id)

    except Exception as e:
        if connection:
            connection.rollback()
        raise Exception(f"Failed to create dataset: {str(e)}")
    finally:
        close_connection(connection)


def activate_dataset(dataset_id):
    """
    Activate a dataset (deactivate others first).

    Args:
        dataset_id: Dataset ID

    Returns:
        int: Number of affected rows
    """
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        # First deactivate all datasets
        cursor.execute("UPDATE datasets SET is_active = FALSE", ())

        # Then activate the specified dataset
        cursor.execute(
            "UPDATE datasets SET is_active = TRUE WHERE dataset_id = %s",
            (dataset_id,)
        )
        connection.commit()
        return cursor.rowcount

    except Exception as e:
        if connection:
            connection.rollback()
        raise Exception(f"Failed to activate dataset: {str(e)}")
    finally:
        close_connection(connection)


def delete_dataset(dataset_id):
    """
    Delete a dataset.

    Args:
        dataset_id: Dataset ID

    Returns:
        int: Number of affected rows
    """
    query = """
        DELETE FROM datasets
        WHERE dataset_id = %s
    """
    return execute_query(query, (dataset_id,))
