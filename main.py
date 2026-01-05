#load necessary libraries
#Fr loading and handling data
import pandas as pd
# for splitting data
from sklearn.model_selection import train_test_split
# For Training Regression and Classification Models
from sklearn.linear_model import LinearRegression,LogisticRegression

#load dataset
data=pd.read_csv('student_data.csv')
x=data[['study_hours','attendance','assignment_score']]
y_reg=data['final_marks']
y_clf=data['result']


#spliting data in to training and testing data
x_train,x_test,y_reg_train,y_reg_test=train_test_split(x,y_reg,test_size=0.2,random_state=42)
#also wirtten as x_train,x_test i n place of _,_,
_,_,y_clf_train,y_clf_test=train_test_split(x,y_clf,test_size=0.2,random_state=42)

#Training Regression Model
reg_model=LinearRegression()
reg_model.fit(x_train,y_reg_train)

#Training Classification Model
clf_model=LogisticRegression()
clf_model.fit(x_train,y_clf_train)
#Making Regression Predictions
reg_predictions=reg_model.predict(x_test)
print("Predicted Marks:",reg_predictions)
#Making Classification Predictions
clf_predictions=clf_model.predict(x_test)
print("Predicted Result:",clf_predictions)