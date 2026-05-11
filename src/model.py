from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score


def train_model(matches):

    le = LabelEncoder()

    cols = ['team1','team2','toss_winner','toss_decision','venue','winner']

    for col in cols:
        matches[col] = le.fit_transform(matches[col])

    X = matches[['team1','team2','toss_winner','toss_decision','venue']]
    y = matches['winner']

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = LogisticRegression(max_iter=10000)
    model.fit(X_train, y_train)

    pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, pred)

    return model, accuracy