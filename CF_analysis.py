# Import Libraries
import bs4
from bs4 import BeautifulSoup
import requests
import pandas as pd
import numpy as np
import html5lib
import lxml
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.utils import compute_sample_weight
print('Libraries Imported')


####Load and clean FRV data####
frv_2018 = pd.read_csv("fielding_run_value_2018.csv")
frv_2019 = pd.read_csv("fielding_run_value_2019.csv")
frv_2020 = pd.read_csv("fielding_run_value_2020.csv")  
frv_2021 = pd.read_csv("fielding_run_value_2021.csv")
frv_2022 = pd.read_csv("fielding_run_value_2022.csv")
frv_2023 = pd.read_csv("fielding_run_value_2023.csv")
frv_2024 = pd.read_csv("fielding_run_value_2024.csv")
frv_2025 = pd.read_csv("fielding_run_value_2025.csv")
frv_2026 = pd.read_csv("fielding_run_value_2026.csv")

#Combine and format frv dataframes
#Add year column
dataframes = [(frv_2018, 2018), (frv_2019, 2019), (frv_2020, 2020), (frv_2021, 2021), (frv_2022, 2022), (frv_2023, 2023), (frv_2024, 2024), 
              (frv_2025, 2025), (frv_2026, 2026)]
for dataframe, year in dataframes:
    dataframe['Year'] = year
#combine dataframes
frv_all = [frv_2018, frv_2019, frv_2020, frv_2021, frv_2022, frv_2023, frv_2024, frv_2025, frv_2026]
frv_all = pd.concat(frv_all, ignore_index = True)
#Filter out unneeded columns
frv_all = frv_all[["total_runs", "name", "Year"]]

#Normalize names
import unicodedata
import re

def normalize_name(series):
    def normalize_value(value):
        text = unicodedata.normalize('NFKC', str(value))
        text = unicodedata.normalize('NFKD', text)
        text = ''.join(ch for ch in text if not unicodedata.combining(ch))
        text = text.replace('\u00A0', ' ')
        text = re.sub(r'\s+', ' ', text)
        return text.strip()

    return series.astype(str).map(normalize_value)

#Rename columns
frv_all = frv_all.rename(columns={"total_runs": "FRV", "name": "Name"})
#Split name column
frv_all[["Last Name", "First Name"]] = frv_all["Name"].str.split(", ", expand=True)
#Rejoin name column & drop first/last name columns
frv_all["Name"] = frv_all["First Name"] + " " + frv_all["Last Name"]
frv_all.drop(columns=["First Name", "Last Name"], inplace=True)
frv_all["Name"] = normalize_name(frv_all["Name"])
#drop Jr. from end of names
frv_all["Name"] = frv_all["Name"].str.replace(r'\s+Jr\.$', '', regex=True)
frv_all.to_csv("combined_frv.csv", index=False)

####Load and clean OAA data####
oaa_2018 = pd.read_csv("outs_above_average_2018.csv")
oaa_2019 = pd.read_csv("outs_above_average_2019.csv")
oaa_2020 = pd.read_csv("outs_above_average_2020.csv")
oaa_2021 = pd.read_csv("outs_above_average_2021.csv")
oaa_2022 = pd.read_csv("outs_above_average_2022.csv")
oaa_2023 = pd.read_csv("outs_above_average_2023.csv")
oaa_2024 = pd.read_csv("outs_above_average_2024.csv")
oaa_2025 = pd.read_csv("outs_above_average_2025.csv")
oaa_2026 = pd.read_csv("outs_above_average_2026.csv")

#add year column
dataframes = [(oaa_2018, 2018), (oaa_2019, 2019), (oaa_2020, 2020), (oaa_2021, 2021), (oaa_2022, 2022), (oaa_2023, 2023), (oaa_2024, 2024), 
              (oaa_2025, 2025), (oaa_2026, 2026)]
for dataframe, year in dataframes:
    dataframe['Year'] = year
#Combine and format oaa dataframes
oaa_all = [oaa_2018, oaa_2019, oaa_2020, oaa_2021, oaa_2022, oaa_2023, oaa_2024, oaa_2025, oaa_2026]
oaa_all = pd.concat(oaa_all, ignore_index = True)
#Filter out unneeded columns
oaa_all = oaa_all[["entity_name", "outs_above_average", "Year"]]
#Rename columns
oaa_all = oaa_all.rename(columns={"entity_name": "Name", "outs_above_average": "OAA"})
#Split name column
oaa_all[["Last Name", "First Name"]] = oaa_all["Name"].str.split(", ", expand=True)
#Rejoin name column & drop first/last name columns
oaa_all["Name"] = oaa_all["First Name"] + " " + oaa_all["Last Name"]
oaa_all.drop(columns=["First Name", "Last Name"], inplace=True)
oaa_all["Name"] = normalize_name(oaa_all["Name"])
#drop Jr. from end of names
oaa_all["Name"] = oaa_all["Name"].str.replace(r'\s+Jr\.$', '', regex=True)
oaa_all.to_csv("combined_oaa.csv", index=False)

####Load and clean Jump data####
jump_2018 = pd.read_csv("outfield_jump_data_2018.csv")
jump_2019 = pd.read_csv("outfield_jump_data_2019.csv")
jump_2020 = pd.read_csv("outfield_jump_data_2020.csv")
jump_2021 = pd.read_csv("outfield_jump_data_2021.csv")
jump_2022 = pd.read_csv("outfield_jump_data_2022.csv")
jump_2023 = pd.read_csv("outfield_jump_data_2023.csv")
jump_2024 = pd.read_csv("outfield_jump_data_2024.csv")
jump_2025 = pd.read_csv("outfield_jump_data_2025.csv")
jump_2026 = pd.read_csv("outfield_jump_data_2026.csv")

#add year column
dataframes = [(jump_2018, 2018), (jump_2019, 2019), (jump_2020, 2020), (jump_2021, 2021), (jump_2022, 2022), (jump_2023, 2023), (jump_2024, 2024),
                (jump_2025, 2025), (jump_2026, 2026)]
for dataframe, year in dataframes:
    dataframe['Year'] = year
#Combine and format jump dataframes
jump_all = [jump_2018, jump_2019, jump_2020, jump_2021, jump_2022, jump_2023, jump_2024, jump_2025, jump_2026]
jump_all = pd.concat(jump_all, ignore_index = True)
#Filter out unneeded columns
jump_all = jump_all[["name_display_first_last", "rel_league_bootup_distance","f_bootup_distance", "Year"]]
#Rename columns
jump_all = jump_all.rename(columns={"name_display_first_last": "Name", "rel_league_bootup_distance": "Jump", "f_bootup_distance": "Feet Covered"})
#Normalize names
jump_all["Name"] = normalize_name(jump_all["Name"])
#drop Jr. from end of names
jump_all["Name"] = jump_all["Name"].str.replace(r'\s+Jr\.$', '', regex=True)
#Create CSV file for combined jump data
jump_all.to_csv("combined_jump_data.csv", index=False)

####Join FRV and OAA dataframes on name column####
frv_oaa = pd.merge(frv_all, oaa_all, on=["Name", "Year"], how="inner")
#Drop rows where the year doesn't match
#frv_oaa = frv_oaa[frv_oaa["Year_x"] == frv_oaa["Year_y"]]
#frv_oaa = frv_oaa.rename(columns={"Year_x": "Year"})
#frv_oaa = frv_oaa.drop(columns=["Year_y"])
#frv_oaa.to_csv("combined_frv_oaa.csv", index=False)
#frv_oaa.head()

####Join combined FRV/OAA dataframe with jump data on name and year columns####
frv_oaa_jump = pd.merge(frv_oaa, jump_all, on=["Name", "Year"], how="inner")
#Drop rows where the year doesn't match
#frv_oaa_jump = frv_oaa_jump[frv_oaa_jump["Year_x"] == frv_oaa_jump["Year_y"]]
#frv_oaa_jump = frv_oaa_jump.rename(columns={"Year_x": "Year"})
#frv_oaa_jump = frv_oaa_jump.drop(columns=["Year_y"])
#frv_oaa_jump.to_csv("combined_frv_oaa_jump.csv", index=False)


####Import CSV files####
df_2018 = pd.read_csv("Center_fielder_fielding_data_2018.csv")
df_2019 = pd.read_csv("Center_fielder_fielding_data_2019.csv")
df_2020 = pd.read_csv("Center_fielder_fielding_data_2020.csv")
df_2021 = pd.read_csv("Center_fielder_fielding_data_2021.csv")
df_2022 = pd.read_csv("Center_fielder_fielding_data_2022.csv")
df_2023 = pd.read_csv("Center_fielder_fielding_data_2023.csv")
df_2024 = pd.read_csv("Center_fielder_fielding_data_2024.csv")
df_2025 = pd.read_csv("Center_fielder_fielding_data_2025.csv")
df_2026 = pd.read_csv("Center_fielder_fielding_data_2026.csv")

####Append gold glove winner/year column####
dataframes = [(df_2018, 2018), (df_2019, 2019), (df_2020, 2020), (df_2021, 2021), (df_2022, 2022), (df_2023, 2023), (df_2024, 2024), 
              (df_2025, 2025), (df_2026, 2026)]
for dataframe, year in dataframes:
    dataframe['gold_glove'] = 0
    dataframe['Year'] = year

#Combine all fielding data
fielding_dfs = [df_2018, df_2019, df_2020, df_2021, df_2022, df_2023, df_2024, df_2025, df_2026]
field_total = pd.concat(fielding_dfs, ignore_index=True)
field_total["Name"] = normalize_name(field_total["Name"])
#drop Jr. from end of names in fielding data
field_total["Name"] = field_total["Name"].str.replace(r'\s+Jr\.$', '', regex=True)

#Add gold glove winner by year column to combined fielding data
gold_glove_winners = {2018: ["Jackie Bradley", "Ender Inciarte"],
                      2019: ["Kevin Kiermaier", "Lorenzo Cain"],
                      2020: ["Luis Robert", "Trent Grisham"],
                      2021: ["Michael A. Taylor", "Harrison Bader"],
                      2022: ["Myles Straw", "Trent Grisham"],
                      2023: ["Kevin Kiermaier", "Brenton Doyle"],
                      2024: ["Daulton Varsho", "Brenton Doyle"],
                      2025: ["Ceddanne Rafaela", "Pete Crow-Armstrong"]}
def assign_gold_glove(row):
    if row["Name"] in gold_glove_winners.get(row["Year"], []):
        return 1
    else:
        return 0
field_total["gold_glove"] = field_total.apply(assign_gold_glove, axis=1)

# Join the combined fielding data with FRV and OAA values by Name and Year
field_total_frv_oaa = pd.merge(field_total, frv_oaa_jump, on=["Name", "Year"], how="inner")
field_total_frv_oaa.to_csv("combined_fielding_data.csv", index=False)
#Drop rows where the year doesn't match
#field_total_frv_oaa = field_total_frv_oaa[field_total_frv_oaa["Year_x"] == field_total_frv_oaa["Year_y"]]
#field_total_frv_oaa = field_total_frv_oaa.rename(columns={"Year_x": "Year"})
#field_total_frv_oaa = field_total_frv_oaa.drop(columns=["Year_y"])

####Format data for analysis####

#Drop rows that didn't have a minimum of 672 innings played
field_total_frv_oaa = field_total_frv_oaa[field_total_frv_oaa["Inn"] >= 672]
#Drop unneeded columns
df_all = field_total_frv_oaa.drop(columns=["Unnamed: 0", "Rk", "Age", "G", "GS", "CG", "Inn", "Tm", "Lg", "FRV", "Rtot/yr", "Rdrs/yr", "Rof.1", "Feet Covered"])
#Exclude 2020 data due to shortened season
df_all = df_all[df_all["Year"] != 2020]
#Final CSV file
df_all.to_csv("final_data.csv", index=False)
#Set name as index
df_all = df_all.set_index("Name")

####ANALYSIS####

#Find Correlations
df_corr = df_all.drop(columns = ["Year"])
df_corr = df_corr.corr()
plt.figure(figsize=(10, 8))
sns.heatmap(df_corr, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5)
plt.show()
df_corr.to_csv("correlation_matrix.csv")

#Horizontal bar chart of correlation values
correlation_values = df_all.corr()['gold_glove'].drop('Year').drop('gold_glove')
correlation_values.plot(kind='barh', figsize=(10, 8))
plt.title('Correlation of Variables with Gold Glove Wins')
plt.xlabel('Correlation Coefficient')
plt.ylabel('Variables')
plt.grid(axis='x')
plt.show()

#Visualization
sns.boxplot(x="gold_glove", y="Ch", data=df_all)
plt.show()
sns.boxplot(x="gold_glove", y="PO", data=df_all)
plt.show()
sns.boxplot(x="gold_glove", y="Rdrs", data=df_all)
plt.show()
sns.boxplot(x="gold_glove", y="Rpm", data=df_all)
plt.show()
#sns.boxplot(x="gold_glove", y="FRV", data=df_all)
#plt.show()
sns.boxplot(x="gold_glove", y="OAA", data=df_all)
plt.show()
sns.boxplot(x="gold_glove", y="Jump", data=df_all)
plt.show()
#sns.boxplot(x="gold_glove", y="Feet Covered", data=df_all)
#plt.show()

#Normalize data
from sklearn.preprocessing import MinMaxScaler
from sklearn.preprocessing import StandardScaler

df_norm = df_all.drop(columns = ["Year"])
scaler = StandardScaler()
df_norm_scaled = scaler.fit_transform(df_norm.drop(columns=["gold_glove"]))
df_norm_scaled = pd.DataFrame(df_norm_scaled, columns=df_norm.drop(columns=["gold_glove"]).columns)
df_norm_scaled["gold_glove"] = df_norm["gold_glove"].values
df_norm_scaled["Name"] = df_all.index
df_norm_scaled = df_norm_scaled.set_index("Name")
df_norm_scaled.to_csv("normalized_data.csv", index=True)

#Pearson correlation
from scipy import stats

for params in ['Rdrs', 'Rpm', 'OAA', 'Jump']:
    pearson_coef, p_value = stats.pearsonr(df_all[params], df_all['gold_glove'])
    print(f"Pearson Correlation Coefficient for {params}: {pearson_coef}, P-value: {p_value}")

####Multi-class classification####
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.multiclass import OneVsOneClassifier
from sklearn.metrics import accuracy_score

#Assign MCC variable and test variables
df_MCC = df_norm_scaled
X = df_MCC.drop('gold_glove', axis=1)
y = df_MCC['gold_glove']

#Drop variables with a correlation under 0.2
#df_MCC = df_MCC.drop(columns=["E", "DP", "Fld%", "Rgood","RF/9", "RF/G"])
#Drop Rdrs and related variables
#df_MCC = df_MCC.drop(columns=["Rtz", "Rof", "Rdrs", "Rdrs/yr", "Rpm", "Rof.1"])

####Decision Tree Classification####
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.utils.class_weight import compute_sample_weight

values = range(1, 100, 1)
tree_depth = range(1, 101, 1)
tree_accuracy_scores = []

for value in values:
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=value/100, random_state=42)
    for depth in tree_depth:
        w_train = compute_sample_weight(class_weight='balanced', y=y_train)
        gold_tree = DecisionTreeClassifier(criterion="entropy", max_depth=depth)
        gold_tree.fit(X_train, y_train, sample_weight=w_train)
        gold_pred = gold_tree.predict(X_test)
        tree_accuracy_scores.append((value, depth, accuracy_score(y_test, gold_pred)))
max_tree_accuracy = max(tree_accuracy_scores, key=lambda x: x[2])
print(f"Best Decision Tree Accuracy: {max_tree_accuracy[2]} with test size {max_tree_accuracy[0]/10} and max depth {max_tree_accuracy[1]}")

#Save Decision Tree accuracy scores to csv file
tree_accuracy_scores_df = pd.DataFrame(tree_accuracy_scores, columns=["Test Size", "Max Depth", "Accuracy"])
tree_accuracy_scores_df.to_csv("Accuracy_score_Decision_Tree.csv", index=False)

#gold_pred = gold_tree.predict(X_test)
#print(f"Decision Tree Accuracy: {accuracy_score(y_test, gold_pred)}")
#plot_tree(gold_tree)
#plt.show()

#gold_pred_df = pd.DataFrame(gold_pred, columns=["Predicted"])
#tree_results = pd.concat([X_test.reset_index(drop=False), y_test.reset_index(drop=True), gold_pred_df], axis=1)
#tree_results.to_csv("Decision_Tree_Results.csv", index=False)

#K=Nearest Neighbors Classification#
from sklearn.neighbors import KNeighborsClassifier

values = range(1, 10, 1)
neighbors = range(1, 11, 1)
knn_accuracy_scores = []
for value in values:
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=value/10, random_state=42)
    for neighbor in neighbors:
        knn_classifier = KNeighborsClassifier(n_neighbors=neighbor)
        knn_model = knn_classifier.fit(X_train, y_train)
        yhat = knn_model.predict(X_test)
        knn_accuracy_scores.append((value, neighbor, accuracy_score(y_test, yhat)))

#Save KNN accuracy scores to csv file
knn_accuracy_scores_df = pd.DataFrame(knn_accuracy_scores, columns=["Test Size", "Neighbors", "Accuracy"])
knn_accuracy_scores_df.to_csv("Accuracy_score_KNN.csv", index=False)

#Random Forest Classification
from sklearn.ensemble import RandomForestClassifier

print("Starting Random Forest Classification...")
values = range(1, 10, 1)
estimators = range(1, 201, 1)
RFC_scores = []
for value in values:
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=value/10, random_state=42)
    for estimator in estimators:
        rfc = RandomForestClassifier(n_estimators=estimator, random_state=42, class_weight='balanced')
        rfc_model = rfc.fit(X_train, y_train)
        y_pred = rfc_model.predict(X_test)
        RFC_scores.append((value, estimator, accuracy_score(y_test, y_pred)))

#Save Random Forest accuracy scores to csv file
RFC_scores_df = pd.DataFrame(RFC_scores, columns=["Test Size", "Estimators", "Accuracy"])
RFC_scores_df.to_csv("Accuracy_score_RFC.csv", index=False)
print("Random Forest Classification Completed.")

#Support Vector Machine Classification
from sklearn.svm import SVC, LinearSVC
from sklearn.metrics import roc_auc_score

values = range(1, 10, 1)
SVM_scores = []
for value in values:
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=value/10, random_state=42)
    svm = SVC(kernel='linear', probability=True, random_state=42, class_weight='balanced')
    svm_model = svm.fit(X_train, y_train)
    y_pred = svm_model.decision_function(X_test)
    SVM_scores.append((value, roc_auc_score(y_test, y_pred)))

#Save SVM accuracy scores to csv file
SVM_scores_df = pd.DataFrame(SVM_scores, columns=["Test Size", "Accuracy"])
SVM_scores_df.to_csv("Accuracy_score_SVM.csv", index=False)



####Final Models: Based off highest accuracy scores####

#Build new test dataframe from 2025 data
data_2025 = df_all[df_all["Year"] == 2025]
X_2025 = data_2025.drop(["Year", "gold_glove"], axis=1)
scaler = StandardScaler()
X_2025_norm = scaler.fit_transform(X_2025)
X_2025_norm = pd.DataFrame(X_2025_norm, columns=X_2025.columns)                 
X_2025_norm["Name"] = X_2025.index
X_2025_norm = X_2025_norm.set_index("Name")
#print(X_2025_norm.head())

#Predict probabilities for 2025 gold glove winners using Decision Tree
#Test using accuracy score of 37% and depths of 16 and 53
X = df_MCC.drop('gold_glove', axis=1)
y = df_MCC['gold_glove']
X_Train, X_Test, y_Train, y_Test = train_test_split(X, y, test_size= 0.37, random_state=42)
gold_tree = DecisionTreeClassifier(criterion='entropy', max_depth=53)
gold_tree.fit(X_Train, y_Train)
gold_prob = gold_tree.predict_proba(X_2025_norm)
gold_prob_df = pd.DataFrame(gold_prob, columns=gold_tree.classes_)
gold_prob_df["Name"] = X_2025.index
gold_prob_df["gold_glove"] = data_2025["gold_glove"].values
gold_prob_df = gold_prob_df.set_index("Name")
gold_prob_df.to_csv("2025_gold_glove_probabilities_tree.csv", index=True)

#Predict probabilities for 2025 gold glove winners using KNN
#Test using test size of 20% and neighbors of 2 and 10
X_Train, X_Test, y_Train, y_Test = train_test_split(X, y, test_size=0.2, random_state=42)
knn_classifier = KNeighborsClassifier(n_neighbors=2)
knn_model = knn_classifier.fit(X_Train, y_Train)
knn_prob = knn_model.predict_proba(X_2025_norm)
knn_prob_df = pd.DataFrame(knn_prob, columns=knn_model.classes_)
knn_prob_df["Name"] = X_2025.index
knn_prob_df["gold_glove"] = data_2025["gold_glove"].values
knn_prob_df = knn_prob_df.set_index("Name")
knn_prob_df.to_csv("2025_gold_glove_probabilities_knn.csv", index=True)

#Predict probabilities for 2025 gold glove winners using RFC
X_Train, X_Test, y_Train, y_Test = train_test_split(X, y, test_size=0.2, random_state=42)
rfc = RandomForestClassifier(n_estimators=200, random_state=42, class_weight='balanced')
rfc_model = rfc.fit(X_Train, y_Train)
rfc_prob = rfc_model.predict_proba(X_2025_norm)
rfc_prob_df = pd.DataFrame(rfc_prob, columns=rfc_model.classes_)
rfc_prob_df["Name"] = X_2025.index
rfc_prob_df["gold_glove"] = data_2025["gold_glove"].values
rfc_prob_df = rfc_prob_df.set_index("Name")
rfc_prob_df.to_csv("2025_gold_glove_probabilities_rfc.csv", index=True)

#Predict probabilities for 2025 gold glove winners using SVM
X_Train, X_Test, y_Train, y_Test = train_test_split(X, y, test_size=0.2, random_state=42)
svm = SVC(kernel='linear', probability=True, random_state=42, class_weight='balanced')
svm_model = svm.fit(X_Train, y_Train)
svm_prob = svm_model.predict_proba(X_2025_norm)
svm_prob_df = pd.DataFrame(svm_prob, columns=svm_model.classes_)
svm_prob_df["Name"] = X_2025.index
svm_prob_df["gold_glove"] = data_2025["gold_glove"].values
svm_prob_df = svm_prob_df.set_index("Name")
svm_prob_df.to_csv("2025_gold_glove_probabilities_svm.csv", index=True)

########RFC and SVM seem to have worked best. Try ensemble method together

####Ensemble model####

#Define base models
clf1 = RandomForestClassifier()
clf2 = SVC(probability=True)

#Create ensemble model
from sklearn.ensemble import VotingClassifier
ensemble = VotingClassifier(estimators=[('rf', clf1), ('svc', clf2)], voting='soft')

#Loop test size to find optimal
ensemble_scores = []
values = range(1, 10, 1)
for value in values:
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size= value/10, random_state=42)
    ensemble_model = ensemble.fit(X_train, y_train)
    y_pred = ensemble_model.predict(X_test)
    ensemble_scores.append((value, accuracy_score(y_test, y_pred)))
ensemble_scores_df = pd.DataFrame(ensemble_scores, columns=["Test Size", "Accuracy"])
ensemble_scores_df.to_csv("Accuracy_score_ensemble.csv", index=True)

###Most tests show 20% sample size as most accurate
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.2, random_state=42)
ensemble_model = ensemble.fit(X_train, y_train)
y_prob = ensemble_model.predict_proba(X_2025_norm)
ensemble_df = pd.DataFrame(y_prob, columns=ensemble_model.classes_)
ensemble_df["Name"] = X_2025.index
ensemble_df["gold_glove"] = data_2025["gold_glove"].values
ensemble_df = ensemble_df.set_index("Name")
ensemble_df.to_csv("2025_gold_glove_probabilities_ensemble.csv", index=True)

###seems to have worked very well. will expand to all seasons back to 2018 to confirm

#loop through each year
years = [2018, 2019, 2021, 2022, 2023, 2024, 2025]
for year in years:
    #normalize data for each year
    data = df_all[df_all["Year"] == year]
    x = data.drop(["Year", "gold_glove"], axis=1)
    scaler = StandardScaler()
    x_norm = scaler.fit_transform(x)
    x_norm = pd.DataFrame(x_norm, columns=x.columns)                 
    x_norm["Name"] = x.index
    x_norm = x_norm.set_index("Name")
    #predict probabilities using ensemble
    y_prob = ensemble_model.predict_proba(x_norm)
    ensemble_df = pd.DataFrame(y_prob, columns=ensemble_model.classes_)
    ensemble_df["Name"] = x.index
    ensemble_df["gold_glove"] = data["gold_glove"].values
    ensemble_df = ensemble_df.set_index("Name")
    #creat csv for each year
    ensemble_df.to_csv("{}_gold_glove_probabilities_ensemble.csv".format(year), index=True)

####Improve Accuracy: Try to get accuracy score higher by removing redundant variables
#Use select K best to narrow down selected parameters

#Select K best features based on correlation with target variable
""" from sklearn.feature_selection import SelectKBest, f_classif
X = df_MCC.drop('gold_glove', axis=1)
y = df_MCC['gold_glove']
selector = SelectKBest(score_func=f_classif, k=10)
X_new = selector.fit_transform(X, y)
selected_features = X.columns[selector.get_support()]
print("Selected Features:", selected_features)

#Set df_MCC to only include selected features and target variable
df_MCC = df_MCC[selected_features.tolist() + ['gold_glove']]

#Train/test split
X = df_MCC.drop('gold_glove', axis=1)
y = df_MCC['gold_glove']

#Loop test size to find optimal
ensemble_scores = []
values = range(1, 10, 1)
for value in values:
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size= value/10, random_state=42)
    ensemble_model = ensemble.fit(X_train, y_train)
    y_pred = ensemble_model.predict(X_test)
    ensemble_scores.append((value, accuracy_score(y_test, y_pred)))
ensemble_scores_df = pd.DataFrame(ensemble_scores, columns=["Test Size", "Accuracy"])
ensemble_scores_df.to_csv("Accuracy_score_selectK_ensemble.csv", index=True) """

###Actually lowers accuracy scores

####Predict 2026 winners####
#Load data
data_2026 = pd.read_csv("combined_fielding_data.csv")
#Drop unneeded columns
data_2026 = data_2026.drop(columns=["Unnamed: 0", "Rk", "Age", "G", "GS", "CG", "Inn", "Tm", "Lg", "FRV", "Rtot/yr", "Rdrs/yr", "Rof.1", "Feet Covered"])
#Filter for 2026 data
data_2026 = data_2026[data_2026["Year"] == 2026]
#Set name as index
data_2026 = data_2026.set_index("Name")

#Normalize data
norm_2026 = data_2026.drop(columns = ["Year"])
scaler = StandardScaler()
norm_2026_scaled = scaler.fit_transform(norm_2026.drop(columns=["gold_glove"]))
norm_2026_scaled = pd.DataFrame(norm_2026_scaled, columns=norm_2026.drop(columns=["gold_glove"]).columns)
#norm_2026_scaled["gold_glove"] = norm_2026["gold_glove"].values
norm_2026_scaled["Name"] = norm_2026.index
norm_2026_scaled = norm_2026_scaled.set_index("Name")

#Define base models
clf1 = RandomForestClassifier()
clf2 = SVC(probability=True)
#Create Voting Classifier
ensemble = VotingClassifier(estimators=[('rf', clf1), ('svc', clf2)], voting='soft')
#Train Test split
X = df_MCC.drop('gold_glove', axis=1)
y = df_MCC['gold_glove']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.2, random_state=42)
#Fit model
ensemble_model = ensemble.fit(X_train, y_train)
#Predict 2026 data
y_prob = ensemble_model.predict_proba(norm_2026_scaled)
ensemble_df = pd.DataFrame(y_prob, columns=ensemble_model.classes_)
ensemble_df["Name"] = data_2026.index
#ensemble_df["gold_glove"] = data_2026["gold_glove"].values
ensemble_df = ensemble_df.set_index("Name")
ensemble_df.to_csv("2026_gold_glove_probabilities_ensemble.csv", index=True)

print("Code Done")