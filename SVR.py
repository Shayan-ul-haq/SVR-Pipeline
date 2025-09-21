svr_pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('svr', SVR())
])
