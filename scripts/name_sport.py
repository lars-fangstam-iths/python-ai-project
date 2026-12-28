# cd /Users/larsfangstam/Desktop/repos_learning/python-ai-project && python3 -c "
# from pathlib import Path
# import pandas as pd
# import numpy as np
# from sklearn.ensemble import RandomForestRegressor
# from sklearn.preprocessing import LabelEncoder
# from sklearn.model_selection import train_test_split
# from sklearn.metrics import mean_absolute_error, mean_squared_error

# DATA_PATH = Path('practice/data/olympics_dataset_cleaned.csv')

# print('=' * 80)
# print('OLYMPIC SPORT RECOMMENDATION SYSTEM - ML VERSION')
# print('=' * 80)

# # Load data
# data = pd.read_csv(DATA_PATH)
# print(f'\n✓ Loaded dataset with {len(data)} records')

# # Extract first name
# data['first_name'] = data['Name'].str.split().str[0].str.lower()
# data['medal_binary'] = (data['Medal'] != 'No medal').astype(int)

# print(f'✓ Found {data[\"first_name\"].nunique()} unique first names')
# print(f'✓ Found {data[\"Sport\"].nunique()} unique sports')

# # Create aggregated training data
# training_data = data.groupby(['first_name', 'Sport']).agg({
#     'medal_binary': 'sum',
#     'player_id': 'count',
# }).reset_index()

# training_data.columns = ['first_name', 'sport', 'medal_count', 'num_athletes']
# training_data = training_data[training_data['num_athletes'] >= 2]

# print(f'\n✓ Created {len(training_data)} training samples')
# print(f'  Average medals: {training_data[\"medal_count\"].mean():.2f}')
# print(f'  Max medals: {int(training_data[\"medal_count\"].max())}')

# # Encode and train
# le_first_name = LabelEncoder()
# le_sport = LabelEncoder()

# training_data['first_name_encoded'] = le_first_name.fit_transform(training_data['first_name'])
# training_data['sport_encoded'] = le_sport.fit_transform(training_data['sport'])

# X = training_data[['first_name_encoded', 'sport_encoded', 'num_athletes']]
# y = training_data['medal_count']

# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# print('\n' + '=' * 80)
# print('TRAINING REGRESSION MODEL')
# print('=' * 80)

# model = RandomForestRegressor(n_estimators=100, max_depth=15, random_state=42, n_jobs=-1)
# model.fit(X_train, y_train)
# print('✓ Model trained successfully')

# # Evaluate
# train_score = model.score(X_train, y_train)
# test_score = model.score(X_test, y_test)
# y_pred = model.predict(X_test)
# mae = mean_absolute_error(y_test, y_pred)
# rmse = mean_squared_error(y_test, y_pred) ** 0.5

# print(f'\nModel Performance:')
# print(f'  R² Score (Train): {train_score:.3f}')
# print(f'  R² Score (Test):  {test_score:.3f}')
# print(f'  MAE (Test):       {mae:.3f} medals')
# print(f'  RMSE (Test):      {rmse:.3f} medals')

# # Feature importance
# print(f'\nFeature Importance:')
# for name, importance in zip(['First Name', 'Sport', 'Number of Athletes'], model.feature_importances_):
#     print(f'  {name:20s}: {importance:.3f}')

# # Recommendation function
# def recommend_sports(fname, top_n=5):
#     fname_lower = fname.lower()
#     if fname_lower not in le_first_name.classes_:
#         fname_encoded = np.mean(range(len(le_first_name.classes_)))
#         is_known = False
#     else:
#         fname_encoded = le_first_name.transform([fname_lower])[0]
#         is_known = True
    
#     predictions = []
#     for sport in le_sport.classes_:
#         sport_encoded = le_sport.transform([sport])[0]
#         avg_athletes = max(1, training_data[training_data['first_name']==fname_lower]['num_athletes'].mean() if is_known else training_data['num_athletes'].median())
#         pred = model.predict([[fname_encoded, sport_encoded, avg_athletes]])[0]
#         hist_count = len(data[(data['first_name']==fname_lower) & (data['Sport']==sport)])
#         conf = min(1.0, hist_count / 10.0)
#         predictions.append({'sport': sport, 'predicted_medals': max(0, pred), 'historical_records': hist_count, 'confidence': conf})
    
#     return pd.DataFrame(predictions).sort_values('predicted_medals', ascending=False).head(top_n).reset_index(drop=True), is_known

# # Test
# print('\n' + '=' * 80)
# print('SPORT RECOMMENDATIONS')
# print('=' * 80 + '\n')

# for name in ['Michael', 'John', 'Anna', 'Maria', 'Lars']:
#     recs, known = recommend_sports(name, top_n=5)
#     status = '✓ KNOWN' if known else '⚠ UNKNOWN'
#     print(f'\n{\"=\" * 70}')
#     print(f'Recommendations for: {name} {status}')
#     print(f'{\"=\" * 70}')
#     for idx, row in recs.iterrows():
#         stars = '★' * min(5, int(row['confidence'] * 5) + 1)
#         print(f'{idx+1}. {row[\"sport\"]:22s} | Medals: {row[\"predicted_medals\"]:5.2f} | Records: {int(row[\"historical_records\"]):3d} | Confidence: {stars} ({row[\"confidence\"]:.0%})')

# print('\n' + '=' * 80)
# print('Analysis Complete!')
# print('=' * 80)
# "