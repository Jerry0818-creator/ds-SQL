import os
import kagglehub
from pathlib import Path
import shutil


src = kagglehub.dataset_download("utsavdey1410/food-nutrition-dataset")
dst = "/home/jerry/deferment courses/ds-SQL/data/food-nutrition-dataset"
shutil.copytree(src,dst,dirs_exist_ok=True)


# Run this code to download the dataset from Kaggle and copy it to the specified destination folder. Make sure you have the necessary permissions to write to the 
# destination folder and run this terminal command to set 755 on dir and 644 on dst file:
# find "/home/jerry/deferment courses/ds-SQL/data/food-nutrition-dataset" -type d -exec chmod 755 {} + && find "/home/jerry/deferment courses/ds-SQL/data/food-nutrition-dataset" -type f -exec chmod 644 {} +