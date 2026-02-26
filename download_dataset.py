import os
import zipfile

def download_kaggle_dataset():
    os.system("kaggle datasets download -d y0ussefkandil/bmw-sales2010-2024 -p data/raw")

    for file in os.listdir("data/raw"):
        if file.endswith(".zip"):
            with zipfile.ZipFile(f"data/raw/{file}", 'r') as zip_ref:
                zip_ref.extractall("data/raw")
            os.remove(f"data/raw/{file}")

if __name__ == "__main__":
    download_kaggle_dataset()