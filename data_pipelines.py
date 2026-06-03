from src.extract import extract_data
from src.transform import transform_data
from src.load import push_folder_to_github

FOLDER_TO_PUSH = "C:\Users\OnaiMuchechetere\OneDrive - Projecting Success Ltd\Documents\L7 Software Engineering\Day 2\ProductReviews-ETL-ML-Pipeline-main"
GITHUB_REPO_URL = " https://github.com/Tech-creator-neo/ProductReviews-ETL-ML-Pipeline.git"
COMMIT_MSG = "Initial commit"

def main():
    df_reviews, products_df = extract_data()
    combined_df = transform_data(df_reviews, products_df)
    push_folder_to_github()  # publishes processed dataset
    print("Pipeline completed successfully!")

if __name__ == "__main__":
    main()
