"""
Model evaluations repository for database operations related to model evaluations.
"""

from database.connection import execute_query, get_connection, close_connection


def save_evaluation(dataset_id, service_id, accuracy, precision_score,
                    recall, f1_score, tp, fp, tn, fn):
    """
    Save a model evaluation.

    Args:
        dataset_id: Dataset ID used for evaluation
        service_id: Detection service ID evaluated
        accuracy: Accuracy score
        precision_score: Precision score
        recall: Recall score
        f1_score: F1 score
        tp: True positives
        fp: False positives
        tn: True negatives
        fn: False negatives

    Returns:
        int: ID of created evaluation
    """
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO model_evaluations (dataset_id, service_id, accuracy,
                                           precision_score, recall, f1_score,
                                           tp, fp, tn, fn)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """,
            (dataset_id, service_id, accuracy, precision_score, recall,
             f1_score, tp, fp, tn, fn)
        )
        evaluation_id = cursor.lastrowid
        connection.commit()
        return evaluation_id

    except Exception as e:
        if connection:
            connection.rollback()
        raise Exception(f"Failed to save evaluation: {str(e)}")
    finally:
        close_connection(connection)


def get_evaluation_by_id(evaluation_id):
    """
    Get evaluation by ID.

    Args:
        evaluation_id: Evaluation ID

    Returns:
        dict with evaluation data or None if not found
    """
    query = """
        SELECT evaluation_id, dataset_id, service_id, accuracy,
               precision_score, recall, f1_score, tp, fp, tn, fn,
               evaluated_at
        FROM model_evaluations
        WHERE evaluation_id = %s
    """
    result = execute_query(query, (evaluation_id,), fetch=True)
    if result:
        row = result[0]
        return {
            'evaluation_id': row[0],
            'dataset_id': row[1],
            'service_id': row[2],
            'accuracy': float(row[3]),
            'precision_score': float(row[4]),
            'recall': float(row[5]),
            'f1_score': float(row[6]),
            'tp': row[7],
            'fp': row[8],
            'tn': row[9],
            'fn': row[10],
            'evaluated_at': row[11]
        }
    return None


def get_latest_evaluations(limit=10):
    """
    Get latest evaluations.

    Args:
        limit: Maximum number of results

    Returns:
        list of dicts with evaluation data
    """
    query = """
        SELECT evaluation_id, dataset_id, service_id, accuracy,
               precision_score, recall, f1_score, tp, fp, tn, fn,
               evaluated_at
        FROM model_evaluations
        ORDER BY evaluated_at DESC
        LIMIT %s
    """
    result = execute_query(query, (limit,), fetch=True)
    return [
        {
            'evaluation_id': row[0],
            'dataset_id': row[1],
            'service_id': row[2],
            'accuracy': float(row[3]),
            'precision_score': float(row[4]),
            'recall': float(row[5]),
            'f1_score': float(row[6]),
            'tp': row[7],
            'fp': row[8],
            'tn': row[9],
            'fn': row[10],
            'evaluated_at': row[11]
        }
        for row in result
    ]


def get_all_evaluations():
    """
    Get all evaluations.

    Returns:
        list of dicts with evaluation data
    """
    query = """
        SELECT evaluation_id, dataset_id, service_id, accuracy,
               precision_score, recall, f1_score, tp, fp, tn, fn,
               evaluated_at
        FROM model_evaluations
        ORDER BY evaluated_at DESC
    """
    result = execute_query(query, fetch=True)
    return [
        {
            'evaluation_id': row[0],
            'dataset_id': row[1],
            'service_id': row[2],
            'accuracy': float(row[3]),
            'precision_score': float(row[4]),
            'recall': float(row[5]),
            'f1_score': float(row[6]),
            'tp': row[7],
            'fp': row[8],
            'tn': row[9],
            'fn': row[10],
            'evaluated_at': row[11]
        }
        for row in result
    ]


def delete_evaluation(evaluation_id):
    """
    Delete an evaluation.

    Args:
        evaluation_id: Evaluation ID

    Returns:
        int: Number of affected rows
    """
    query = """
        DELETE FROM model_evaluations
        WHERE evaluation_id = %s
    """
    return execute_query(query, (evaluation_id,))
