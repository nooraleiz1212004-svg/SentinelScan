def is_sql_injection(input_string):

    dangerous_patterns = ["'", "--", "OR 1=1", "DROP TABLE", "UNION SELECT"]
    for pattern in dangerous_patterns:
        if pattern.lower() in input_string.lower():
            return True
    return False