import pandas as pd
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix , ConfusionMatrixDisplay,classification_report
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder

df = pd.read_csv("Cleaned_Superstore.csv")

features = ["Sales","Profit","Discount","Quantity"] # המשתנים שאיתם המודל יקבל החלטות
target = ["Segment"] # המשתנה שאיתו נרצה לחזות לפי פילוח לקוח
le = LabelEncoder()
df['Segment'] = le.fit_transform(df['Segment'])
x = df[features]
y = df[target]
x_train , x_test , y_train , y_test = train_test_split(x,y,test_size=0.2,random_state=42)
clf_gini = DecisionTreeClassifier(criterion="gini",max_depth=4, random_state=42)
clf_gini.fit(x_train,y_train)
plt.figure(figsize=(16,8))
plot_tree(clf_gini,feature_names=features,class_names=["Consumer","Corporate","Home Office"],filled=True,rounded=True)
plt.title("Gini DesicionTree")
plt.tight_layout()
plt.show()

y_pred = clf_gini.predict(x_test)

cm = confusion_matrix(y_test, y_pred)
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=['Consumer', 'Corporate', 'Home Office'])
disp.plot(cmap=plt.cm.Blues)
plt.title("Confusion Matrix - Gini Tree")
plt.show()

print(classification_report(y_test, y_pred, target_names=['Consumer', 'Corporate', 'Home Office']))


clf_entropy= DecisionTreeClassifier(criterion="entropy",max_depth=4, random_state=42)
clf_entropy.fit(x_train,y_train)
plt.figure(figsize=(16,8))
plot_tree(clf_entropy,feature_names=features,class_names=["Consumer","Corporate","Home Office"],filled=True,rounded=True)
plt.title("Entropy DesicionTree")
plt.tight_layout()
plt.show()

y_pred = clf_entropy.predict(x_test)

cm_entropy = confusion_matrix(y_test, y_pred)
disp_entropy = ConfusionMatrixDisplay(confusion_matrix=cm_entropy, display_labels=['Consumer', 'Corporate', 'Home Office'])
disp.plot(cmap=plt.cm.Greens)
plt.title("Confusion Matrix - Entropy Tree")
plt.show()

print(classification_report(y_test, y_pred, target_names=['Consumer', 'Corporate', 'Home Office']))


bonous = x_test.sample(3,random_state = 1)
print(bonous)
predicted = clf_gini.predict(bonous)
print("Gini Predictions",predicted)

predictedEnrtopy = clf_entropy.predict(bonous)
print("Entropy Predictions",predictedEnrtopy)

from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.preprocessing import label_binarize
from sklearn.metrics import roc_auc_score

class_names = ['Consumer', 'Corporate', 'Home Office']
y_testbin = label_binarize(y_test,classes=[0,1,2])

y_prob_tree = clf_gini.predict_proba(x_test)
auc_tree = roc_auc_score(y_testbin, y_prob_tree, multi_class='ovr')
print(f"AUC – Decision Tree (Gini): {auc_tree:.3f}")

rf = RandomForestClassifier(n_estimators=100, max_depth=4, random_state=42)
rf.fit(x_train, y_train)
y_prob_rf = rf.predict_proba(x_test)
auc_rf = roc_auc_score(y_testbin, y_prob_rf, multi_class='ovr')
print(f"AUC – Random Forest: {auc_rf:.3f}")

xgb = XGBClassifier(n_estimators=100, max_depth=4, use_label_encoder=False, eval_metric='mlogloss', random_state=42)
xgb.fit(x_train, y_train)
y_prob_xgb = xgb.predict_proba(x_test)
auc_xgb = roc_auc_score(y_testbin, y_prob_xgb, multi_class='ovr')
print(f"AUC – XGBoost: {auc_xgb:.3f}")
print("\nAUC Comparison Summary:")
print(f"Decision Tree: {auc_tree:.3f}")
print(f"Random Forest: {auc_rf:.3f}")
print(f"XGBoost: {auc_xgb:.3f}")
