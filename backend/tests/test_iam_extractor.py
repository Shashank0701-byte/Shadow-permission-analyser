from unittest.mock import patch, MagicMock
from app.simulation.aws_ingestor import extract_iam_users

def test_iam_extraction():
    mock_client = MagicMock()
    mock_client.list_users.return_value = {
        "Users": [{"UserName": "Intern", "UserId": "ABC"}]
    }
    # We patch the default client creation inside the function
    with patch("boto3.client", return_value=mock_client):
        users = extract_iam_users()
        assert len(users) == 1
        assert users[0]["UserName"] == "Intern"
