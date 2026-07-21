from unittest.mock import patch, MagicMock
from app.simulation.aws_ingestor import extract_iam_users

def test_iam_extraction():
    mock_client = MagicMock()

    # Mock paginator to return multiple pages
    mock_paginator = MagicMock()
    mock_paginator.paginate.return_value = [
        {"Users": [{"UserName": "Intern", "UserId": "ABC"}]},
        {"Users": [{"UserName": "Admin", "UserId": "DEF"}]}
    ]
    mock_client.get_paginator.return_value = mock_paginator

    # We patch the default client creation inside the function
    with patch("boto3.client", return_value=mock_client):
        users = extract_iam_users()
        assert len(users) == 2
        assert users[0]["UserName"] == "Intern"
        assert users[1]["UserName"] == "Admin"
