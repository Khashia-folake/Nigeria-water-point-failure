# Nigeria Rural Water Point Failure (Project 2)

Predicts which water points are likely to have failed, to help agencies decide which to inspect or repair first.

## What is inside
- `notebooks/01-EDA.ipynb`: cleaning, models, clustering and repair list
- `app/app.py`: Streamlit demo
- `models/`: saved model
- `reports/`: repair map and top 500 priority list

## How to run
1. Install the packages: `pip install -r requirements.txt`
2. Run the demo: `streamlit run app/app.py`

To rerun the analysis, download the Nigeria data from the [Water Point Data Exchange](https://www.waterpointdata.org/access-data/), save it as `data/raw/wpdx_enhanced.csv`, then run all cells in the notebook.

## Results
Models compared: logistic regression, k-NN, SVM, random forest, boosting and a neural network. The chosen model is a tuned random forest.

Test on states the model never saw:

| Recall | Precision | ROC-AUC |
|---|---|---|
| 0.54 | 0.42 | 0.66 |

## Limitations
The model is a guide only. It misses many failed points and raises false alarms, so a field visit must confirm each case. Some population estimates used for ranking look unrealistically high.