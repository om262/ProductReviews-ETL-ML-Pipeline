import pandas as pd
from src.transform import transform_data


def test_transform_flattens_and_joins_data(mocker):
    # Fake reviews table
    df_reviews = pd.DataFrame({
        "productId": [1, 2],
        "review": ["Great", "Bad"]
    })

    # Fake products table
    products_df = pd.DataFrame({
        "id": [1, 2],
        "title": ["T-shirt", "Hat"],
        "rating": [
            {"rate": 4.5, "count": 100},
            {"rate": 2.0, "count": 5}
        ]
    })

    # Prevent real file writing
    mocker.patch("pathlib.Path.mkdir")
    mocker.patch("pandas.DataFrame.to_csv")

    # Run the real transform
    combined = transform_data(df_reviews, products_df)

    # Check rating was flattened
    assert "rating_rate" in combined.columns
    assert "rating_count" in combined.columns


    # Check join worked
    assert combined.loc[0, "title"] == "T-shirt"
    assert combined.loc[1, "title"] == "Hat"
