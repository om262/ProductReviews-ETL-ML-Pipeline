import io
from src.extract import extract_data


def test_products_api_is_loaded_into_dataframe(mocker):
    # Fake JSONL file (so extract_data() can run)
    fake_jsonl = '{"product_id": 1, "review": "Nice", "rating": 4}\n'

    # Fake API response (what FakeStore would normally return)
    fake_products = [
        {"id": 10, "title": "T-shirt", "price": 112.99},
        {"id": 11, "title": "Hat", "price": 7.99},
    ]

    # Replace the real file with the fake JSONL
    mocker.patch("builtins.open", return_value=io.StringIO(fake_jsonl))

    # Replace the real API call with the fake API data
    mocker.patch("requests.get").return_value.json.return_value = fake_products

    # Run the real extraction logic
    _, products_df = extract_data()

    # Verify the API JSON became a proper DataFrame
    assert len(products_df) == 2
    assert "title" in products_df.columns
    assert products_df.iloc[0]["price"] == 12.99
