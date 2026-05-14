# Assignment 5: Decision Tree on Diabetes Dataset

## Overview
This assignment implements a Decision Tree Classifier to predict the onset of diabetes based on diagnostic measures.

## Model Performance
- **Accuracy:** 78.57%

### Confusion Matrix
```text
[[83 16]
 [17 38]]
```

### Classification Report
```text
              precision    recall  f1-score   support

           0       0.83      0.84      0.83        99
           1       0.70      0.69      0.70        55

    accuracy                           0.79       154
   macro avg       0.77      0.76      0.77       154
weighted avg       0.78      0.79      0.79       154

```

## Conclusion
The decision tree model successfully learned patterns to classify diabetes outcomes. Decision tree depth was limited to 5 to prevent overfitting.